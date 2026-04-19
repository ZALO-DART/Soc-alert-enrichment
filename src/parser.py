import json
from pathlib import Path


def load_alerts(file_path: str):
    """
    Carga alertas desde un archivo JSON.
    Soporta dos formatos:
    1. Un arreglo JSON: [ {...}, {...} ]
    2. JSON por línea: {...}\n{...}\n
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {file_path}")

    content = path.read_text(encoding="utf-8").strip()

    if not content:
        return []

    # Intentar como JSON completo
    try:
        data = json.loads(content)
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            return [data]
    except json.JSONDecodeError:
        pass

    # Intentar como JSON lines
    alerts = []
    for line_number, line in enumerate(content.splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        try:
            alerts.append(json.loads(line))
        except json.JSONDecodeError as exc:
            print(f"[WARN] Línea {line_number} inválida, se omite: {exc}")

    return alerts