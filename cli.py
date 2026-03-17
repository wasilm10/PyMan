import questionary
import json

from core.requester import send_request
from core.collection import save_collection, load_collection, list_collections
from core.runner import run_collection
from core.exporter import export_json, export_csv

def build_request():
    method = questionary.select(
        "Method",
        choices=["GET", "POST", "PUT", "PATCH", "DELETE"]
    ).ask()

    url = questionary.text("URL").ask()

    headers = questionary.text("Headers (JSON, optional)").ask()
    params = questionary.text("Params (JSON, optional)").ask()
    body = questionary.text("Body (JSON, optional)").ask()

    auth_type = questionary.select(
        "Auth Type",
        choices=["None", "Basic", "Bearer", "API Key"]
    ).ask()

    auth = None

    if auth_type == "Basic":
        auth = {
            "type": "basic",
            "username": questionary.text("Username").ask(),
            "password": questionary.text("Password").ask()
        }

    elif auth_type == "Bearer":
        auth = {
            "type": "bearer",
            "token": questionary.text("Token").ask()
        }

    elif auth_type == "API Key":
        auth = {
            "type": "apikey",
            "key": questionary.text("Key").ask(),
            "value": questionary.text("Value").ask(),
            "in": questionary.select("Add to", choices=["header", "query"]).ask()
        }

    return {
        "method": method,
        "url": url,
        "headers": json.loads(headers) if headers else {},
        "params": json.loads(params) if params else {},
        "body": json.loads(body) if body else {},
        "auth": auth
    }

def main():
    while True:
        action = questionary.select(
            "Choose action",
            choices=[
                "Send Request",
                "Save Collection",
                "Run Collection",
                "Exit"
            ]
        ).ask()

        if action == "Send Request":
            config = build_request()
            res = send_request(config)

            if questionary.confirm("Export result?").ask():
                file = export_json([res])
                print(f"Saved → {file}")

        elif action == "Save Collection":
            name = questionary.text("Collection name").ask()
            config = build_request()
            save_collection(name, config)

        elif action == "Run Collection":
            cols = list_collections()
            name = questionary.select("Select collection", choices=cols).ask()

            use_csv = questionary.confirm("Use CSV?").ask()
            csv_path = None

            if use_csv:
                csv_path = questionary.text("CSV path").ask()

            results = run_collection(load_collection(name), csv_path)

            if questionary.confirm("Export results?").ask():
                fmt = questionary.select(
                    "Format",
                    choices=["JSON", "CSV", "Both"]
                ).ask()

                if fmt == "JSON":
                    print(export_json(results))
                elif fmt == "CSV":
                    print(export_csv(results))
                else:
                    print(export_json(results))
                    print(export_csv(results))

        elif action == "Exit":
            break

if __name__ == "__main__":
    main()