

from fastapi import FastAPI
from .api import router
from .database import create_tables
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

app = FastAPI()

@app.on_event("startup")
def on_startup() -> None:
    """
    FastAPI startup event: create database tables.
    """
    logging.info("Starting up application and creating tables.")
    create_tables()

app.include_router(router)
