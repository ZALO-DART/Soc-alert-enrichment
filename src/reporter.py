from pathlib import Path
import pandas as pd


def ensure_output_dir(output_dir: str):
    Path(output_dir).mkdir(parents=True, exist_ok=True)


def generate_csv(data: list, output_file: str):
    df = pd.DataFrame(data)
    df.to_csv(output_file, index=False, encoding="utf-8")
    return df


def build_summary(df: pd.DataFrame) -> str:
    total_alerts = len(df)

    severity_counts = (
        df["rule_level"]
        .astype(str)
        .value_counts()
        .head(10)
        .to_dict()
        if "rule_level" in df.columns else {}
    )

    top_rules = (
        df["rule_description"]
        .astype(str)
        .value_counts()
        .head(10)
        .to_dict()
        if "rule_description" in df.columns else {}
    )

    top_agents = (
        df["agent_name"]
        .astype(str)
        .value_counts()
        .head(10)
        .to_dict()
        if "agent_name" in df.columns else {}
    )

    top_srcips = (
        df[df["srcip"] != "N/A"]["srcip"]
        .astype(str)
        .value_counts()
        .head(10)
        .to_dict()
        if "srcip" in df.columns else {}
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
        "## IPs origen más repetidas",
    ])

    if top_srcips:
        for ip, count in top_srcips.items():
            lines.append(f"- {ip}: {count}")
    else:
        lines.append("- Sin datos")

    return "\n".join(lines)


def generate_markdown_summary(df: pd.DataFrame, output_file: str):
    summary = build_summary(df)
    Path(output_file).write_text(summary, encoding="utf-8")