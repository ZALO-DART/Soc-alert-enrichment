from parser import load_alerts
from extractor import extract_all
from reporter import ensure_output_dir, generate_csv, generate_markdown_summary


INPUT_FILE = "sample_data/alerts.json"
OUTPUT_DIR = "output"
CSV_FILE = f"{OUTPUT_DIR}/report.csv"
SUMMARY_FILE = f"{OUTPUT_DIR}/summary.md"


def main():
    print("[*] Cargando alertas...")
    alerts = load_alerts(INPUT_FILE)
    print(f"[+] Alertas cargadas: {len(alerts)}")

    if not alerts:
        print("[WARN] No se encontraron alertas en el archivo.")
        return

    print("[*] Extrayendo campos relevantes...")
    extracted_data = extract_all(alerts)
    print(f"[+] Registros procesados: {len(extracted_data)}")

    print("[*] Generando archivos de salida...")
    ensure_output_dir(OUTPUT_DIR)

    df = generate_csv(extracted_data, CSV_FILE)
    generate_markdown_summary(df, SUMMARY_FILE)

    print(f"[OK] CSV generado en: {CSV_FILE}")
    print(f"[OK] Resumen generado en: {SUMMARY_FILE}")


if __name__ == "__main__":
    main()