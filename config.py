import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

COLLECTION_DIR = os.path.join(BASE_DIR, "storage", "collections")
LOG_DIR = os.path.join(BASE_DIR, "storage", "logs")

os.makedirs(COLLECTION_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)