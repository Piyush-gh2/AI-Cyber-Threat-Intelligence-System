from src.parser import load_logs
from src.detection import detect_threats

def analyze_system():
    df = load_logs()
    alerts = detect_threats(df)

    results = []
    for ip, threat in alerts:
        if threat == "Brute Force Attack":
            action = "Block IP and enforce strong authentication."
        elif threat == "Data Exfiltration Risk":
            action = "Monitor downloads and restrict access."
        else:
            action = "Investigate further."

        results.append((ip, threat, action))

    return df, results