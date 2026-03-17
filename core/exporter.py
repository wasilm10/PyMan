import json
import csv
import os
from datetime import datetime
from config import LOG_DIR

def generate_filename(ext):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join(LOG_DIR, f"report_{timestamp}.{ext}")

def export_json(results):
    path = generate_filename("json")
    with open(path, "w") as f:
        json.dump(results, f, indent=4)
    return path

def export_csv(results):
    path = generate_filename("csv")

    keys = ["method", "url", "status", "time", "body"]

    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()

        for r in results:
            writer.writerow({
                "method": r.get("method"),
                "url": r.get("url"),
                "status": r.get("status"),
                "time": r.get("time"),
                "body": (r.get("body") or "")[:200]
            })

    return path