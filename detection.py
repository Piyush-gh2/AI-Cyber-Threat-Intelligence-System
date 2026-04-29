def detect_threats(df):
    alerts = []

    # Brute force detection
    failed_logins = df[df["status"] == "failed"]
    for ip in failed_logins["ip"].unique():
        count = len(failed_logins[failed_logins["ip"] == ip])
        if count >= 3:
            alerts.append((ip, "Brute Force Attack"))

    # Data exfiltration detection
    downloads = df[df["action"] == "download"]
    for ip in downloads["ip"].unique():
        count = len(downloads[downloads["ip"] == ip])
        if count >= 5:
            alerts.append((ip, "Data Exfiltration Risk"))

    return alerts