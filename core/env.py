import json
import os
from config import ENV_DIR

def save_env(name, data):
    with open(os.path.join(ENV_DIR, f"{name}.json"), "w") as f:
        json.dump(data, f, indent=4)

def load_env(name):
    with open(os.path.join(ENV_DIR, f"{name}.json")) as f:
        return json.load(f)