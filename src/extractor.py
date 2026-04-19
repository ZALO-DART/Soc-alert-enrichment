def get_nested(data, *keys, default="N/A"):
    """
    Busca una ruta anidada dentro de un diccionario.
    Ejemplo: get_nested(alert, 'rule', 'id')
    """
    current = data
    for key in keys:
        if not isinstance(current, dict):
            return default
        current = current.get(key, default)
        if current == default:
            return default
    return current


def first_valid(*values, default="N/A"):
    """
    Retorna el primer valor que no sea None, vacío o 'N/A'.
    """
    for value in values:
        if value not in (None, "", "N/A"):
            return value
    return default


def extract_alert_fields(alert: dict) -> dict:
    timestamp = first_valid(
        alert.get("timestamp"),
        alert.get("@timestamp"),
    )

    rule_id = first_valid(
        get_nested(alert, "rule", "id"),
    )

    rule_level = first_valid(
        get_nested(alert, "rule", "level"),
    )

    rule_description = first_valid(
        get_nested(alert, "rule", "description"),
    )

    agent_name = first_valid(
        get_nested(alert, "agent", "name"),
        get_nested(alert, "agent", "id"),
    )

    srcip = first_valid(
        alert.get("srcip"),
        get_nested(alert, "data", "srcip"),
        get_nested(alert, "data", "src_ip"),
        get_nested(alert, "data", "srcip_ip"),
    )

    dstip = first_valid(
        alert.get("dstip"),
        get_nested(alert, "data", "dstip"),
        get_nested(alert, "data", "dest_ip"),
        get_nested(alert, "data", "destip"),
    )

    srcuser = first_valid(
        get_nested(alert, "data", "srcuser"),
    )

    dstuser = first_valid(
        get_nested(alert, "data", "dstuser"),
    )

    command = first_valid(
        get_nested(alert, "data", "command"),
    )

    location = first_valid(
        alert.get("location"),
    )

    decoder_name = first_valid(
        get_nested(alert, "decoder", "name"),
    )

    program_name = first_valid(
        get_nested(alert, "predecoder", "program_name"),
    )

    full_log = first_valid(
        alert.get("full_log"),
        get_nested(alert, "data", "alert", "signature"),
        get_nested(alert, "data", "win", "eventdata", "image"),
    )

    return {
        "timestamp": timestamp,
        "rule_id": rule_id,
        "rule_level": rule_level,
        "rule_description": rule_description,
        "agent_name": agent_name,
        "srcip": srcip,
        "dstip": dstip,
        "srcuser": srcuser,
        "dstuser": dstuser,
        "command": command,
        "location": location,
        "decoder_name": decoder_name,
        "program_name": program_name,
        "full_log": full_log,
    }


def extract_all(alerts: list) -> list:
    return [extract_alert_fields(alert) for alert in alerts]