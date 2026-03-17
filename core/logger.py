import logging
import os
from config import LOG_DIR

log_file = os.path.join(LOG_DIR, "reqrunner.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("reqrunner")