import json
import os
from config import COLLECTION_DIR

def save_collection(name, data):
    path = os.path.join(COLLECTION_DIR, f"{name}.json")
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def load_collection(name):
    path = os.path.join(COLLECTION_DIR, f"{name}.json")
    with open(path) as f:
        return json.load(f)

def list_collections():
    return [f.replace(".json", "") for f in os.listdir(COLLECTION_DIR)]