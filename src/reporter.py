from pathlib import Path
import pandas as pd
import re


def ensure_output_dir(output_dir: str):
    Path(output_dir).mkdir(parents=True, exist_ok=True)


def clean_text(value):
    """
    Limpia valores de texto:
    - convierte None en N/A
    - elimina espacios sobrantes
    - elimina ;;; solo si aparecen al final
    """
    if value is None:
        return "N/A"

    text = str(value).strip()

    if not text:
        return "N/A"

    text = re.sub(r";{3,}\s*$", "", text)
    return text


def generate_csv(data: list, output_file: str):
    df = pd.DataFrame(data)

    # Limpiar nombres de columnas
    df.columns = [clean_text(col) for col in df.columns]

    # Limpiar contenido
    for column in df.columns:
        df[column] = df[column].apply(clean_text)

    df.to_csv(output_file, index=False, encoding="utf-8")
    return df


def build_summary(df: pd.DataFrame) -> str:
    total_alerts = len(df)

    severity_counts = (
        df["rule_level"].astype(str).value_counts().head(10).to_dict()
        if "rule_level" in df.columns else {}
    )

    top_rules = (
        df["rule_description"].astype(str).value_counts().head(10).to_dict()
        if "rule_description" in df.columns else {}
    )

    top_agents = (
        df["agent_name"].astype(str).value_counts().head(10).to_dict()
        if "agent_name" in df.columns else {}
    )

    top_users = (
        df[df["srcuser"] != "N/A"]["srcuser"].astype(str).value_counts().head(10).to_dict()
        if "srcuser" in df.columns else {}
    )

    top_commands = (
        df[df["command"] != "N/A"]["command"].astype(str).value_counts().head(10).to_dict()
        if "command" in df.columns else {}
    )

    top_decoders = (
        df[df["decoder_name"] != "N/A"]["decoder_name"].astype(str).value_counts().head(10).to_dict()
        if "decoder_name" in df.columns else {}
    )

    lines = [
        "# SOC Alert Summary",
        "",
        f"**Total de alertas analizadas:** {total_alerts}",
        "",
        "## Alertas por severidad",
    ]

    if severity_counts:
        for level, count in severity_counts.items():
            lines.append(f"- Nivel {level}: {count}")
    else:
        lines.append("- Sin datos")

    lines.extend([
        "",
        "## Reglas más frecuentes",
    ])

    if top_rules:
        for rule, count in top_rules.items():
            lines.append(f"- {rule}: {count}")
    else:
        lines.append("- Sin datos")

    lines.extend([
        "",
        "## Agentes con más alertas",
    ])

    if top_agents:
        for agent, count in top_agents.items():
            lines.append(f"- {agent}: {count}")
    else:
        lines.append("- Sin datos")

    lines.extend([
        "",
        "## Usuarios origen más frecuentes",
    ])

    if top_users:
        for user, count in top_users.items():
            lines.append(f"- {user}: {count}")
    else:
        lines.append("- Sin datos")

    lines.extend([
        "",
        "## Comandos más observados",
    ])

    if top_commands:
        for command, count in top_commands.items():
            lines.append(f"- {command}: {count}")
    else:
        lines.append("- Sin datos")

    lines.extend([
        "",
        "## Decoders más usados",
    ])

    if top_decoders:
        for decoder, count in top_decoders.items():
            lines.append(f"- {decoder}: {count}")
    else:
        lines.append("- Sin datos")

    return "\n".join(lines)


def generate_markdown_summary(df: pd.DataFrame, output_file: str):
    summary = build_summary(df)
    Path(output_file).write_text(summary, encoding="utf-8")