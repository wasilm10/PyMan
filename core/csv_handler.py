def inject_variables(data, row):
    if isinstance(data, dict):
        return {k: inject_variables(v, row) for k, v in data.items()}

    elif isinstance(data, str):
        for key, val in row.items():
            data = data.replace(f"{{{{{key}}}}}", val)
        return data

    return data