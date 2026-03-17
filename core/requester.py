import requests
import time
import json

from core.auth import apply_auth
from core.logger import logger

from rich import print
from rich.panel import Panel


def send_request(config):
    method = config["method"]
    url = config["url"]

    headers = config.get("headers", {})
    params = config.get("params", {})
    body = config.get("body", {})
    auth_config = config.get("auth")

    auth_headers, auth_params, auth = apply_auth(auth_config)

    headers.update(auth_headers)
    params.update(auth_params)

    logger.info(f"Sending {method} request to {url}")

    start = time.time()

    try:
        response = requests.request(
            method,
            url,
            headers=headers,
            params=params,
            json=body,
            auth=auth
        )

        duration = round((time.time() - start) * 1000, 2)

        logger.info(f"Response: {response.status_code} | {duration} ms")

        # ✅ Parse JSON safely
        try:
            response_body = response.json()
            pretty_body = json.dumps(response_body, indent=2)
        except:
            response_body = response.text
            pretty_body = response_body

        # 🎨 Status color
        color = "green" if response.status_code < 300 else "red"

        # 🔥 Pretty CLI Output
        print(Panel.fit(
            f"[{color}]Status:[/{color}] {response.status_code}\n"
            f"[cyan]Time:[/cyan] {duration} ms\n\n"
            f"[yellow]Response:[/yellow]\n{pretty_body[:1000]}",
            title="API Response",
            border_style="blue"
        ))

        return {
            "method": method,
            "url": url,
            "status": response.status_code,
            "time": duration,
            "body": response_body
        }

    except Exception as e:
        logger.error(f"Request failed: {str(e)}")

        print(Panel.fit(
            f"[red]Error:[/red] {str(e)}",
            title="Request Failed",
            border_style="red"
        ))

        return {"error": str(e)}