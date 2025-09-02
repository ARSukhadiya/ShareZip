
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from . import models, compression
from .database import SessionLocal
from pydantic import BaseModel
from typing import List, Generator
import logging

router = APIRouter()

def get_db() -> Generator[Session, None, None]:
    """
    Dependency that provides a database session.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class DataItemBase(BaseModel):
    name: str

class DataItemInfo(DataItemBase):
    id: int
    original_size: int
    compressed_size: int
    compression_ratio: float

    class Config:
        orm_mode = True

@router.post("/data", response_model=DataItemInfo)
async def create_data_item(
    name: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
) -> DataItemInfo:
    """
    Create a new compressed data item from an uploaded file.
    """
    logging.info(f"Uploading file for data item '{name}'.")
    original_data = await file.read()
    original_size = len(original_data)

    # Validate file size (limit to 10MB)
    if original_size > 10 * 1024 * 1024:
        logging.warning("File too large.")
        raise HTTPException(status_code=413, detail="File too large (max 10MB)")

    # Validate file type (optional: only allow text or binary)
    if not file.content_type.startswith("text") and not file.content_type.startswith("application"):
        logging.warning(f"Unsupported file type: {file.content_type}")
        raise HTTPException(status_code=415, detail="Unsupported file type")

    compressed_data = compression.compress_data(original_data)
    compressed_size = len(compressed_data)

    if original_size > 0:
        compression_ratio = (original_size - compressed_size) / original_size
    else:
        compression_ratio = 0.0

    db_item = models.DataItem(
        name=name,
        original_size=original_size,
        compressed_size=compressed_size,
        compression_ratio=compression_ratio,
        data=compressed_data
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    logging.info(f"Created data item '{name}' with ID {db_item.id}.")
    return db_item

@router.get("/data/{item_id}")
def read_data_item(item_id: int, db: Session = Depends(get_db)) -> dict:
    """
    Retrieve and decompress a data item by its ID.
    """
    logging.info(f"Fetching data item with ID {item_id}.")
    db_item = db.query(models.DataItem).filter(models.DataItem.id == item_id).first()
    if db_item is None:
        logging.error(f"Data item {item_id} not found.")
        raise HTTPException(status_code=404, detail="Item not found")
    try:
        decompressed_data = compression.decompress_data(db_item.data)
    except Exception as e:
        logging.error(f"Decompression failed for item {item_id}: {e}")
        raise HTTPException(status_code=500, detail="Decompression failed")
    return {"name": db_item.name, "decompressed_data": decompressed_data.decode(errors='ignore')}

@router.get("/data", response_model=List[DataItemInfo])
def read_data_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[DataItemInfo]:
    """
    List all data items with pagination.
    """
    logging.info(f"Listing data items: skip={skip}, limit={limit}.")
    items = db.query(models.DataItem).offset(skip).limit(limit).all()
    return items
