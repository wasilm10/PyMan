import csv
from core.requester import send_request
from core.csv_handler import inject_variables
from core.logger import logger

def run_collection(collection, csv_path=None):
    results = []

    if csv_path:
        with open(csv_path) as f:
            reader = csv.DictReader(f)

            for row in reader:
                config = inject_variables(collection, row)
                res = send_request(config)
                results.append(res)
    else:
        res = send_request(collection)
        results.append(res)

    logger.info(f"Executed {len(results)} requests")
    return results