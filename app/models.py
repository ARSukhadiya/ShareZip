
from sqlalchemy import Column, Integer, String, LargeBinary, Float
from .database import Base
from typing import Any

class DataItem(Base):
    """
    SQLAlchemy model for a compressed data item.
    """
    __tablename__ = "data_items"

    id: Any = Column(Integer, primary_key=True, index=True)
    name: Any = Column(String, index=True)
    original_size: Any = Column(Integer)
    compressed_size: Any = Column(Integer)
    compression_ratio: Any = Column(Float)
    data: Any = Column(LargeBinary)
