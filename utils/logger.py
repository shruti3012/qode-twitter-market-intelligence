from loguru import logger
import os

os.makedirs("logs", exist_ok=True)

logger.add(
    "logs/scraper.log",
    rotation="5 MB",
    retention=5,
    level="INFO",
    enqueue=True
)