def apply_auth(auth_config):
    if not auth_config:
        return {}, {}, None

    headers = {}
    params = {}
    auth = None

    t = auth_config.get("type")

    if t == "basic":
        auth = (auth_config["username"], auth_config["password"])

    elif t == "bearer":
        headers["Authorization"] = f"Bearer {auth_config['token']}"

    elif t == "apikey":
        if auth_config["in"] == "header":
            headers[auth_config["key"]] = auth_config["value"]
        else:
            params[auth_config["key"]] = auth_config["value"]

    return headers, params, auth