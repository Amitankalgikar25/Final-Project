import time
import os
from datetime import datetime

# Simple dummy detector script
# Periodically writes an alert line to logs/alerts.txt and creates a small PNG snapshot

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOG_DIR = os.path.join(ROOT, "logs")
SNAP_DIR = os.path.join(ROOT, "snapshots")
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(SNAP_DIR, exist_ok=True)

ALERT_FILE = os.path.join(LOG_DIR, "alerts.txt")

# 1x1 transparent PNG binary (minimal, no external libs needed)
PNG_1x1 = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
    b"\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89"
    b"\x00\x00\x00\x0bIDAT\x08\xd7c\xf8\xff\xff?\x00\x05\xfe\x02\xfeA\xb5>\xdd"
    b"\x00\x00\x00\x00IEND\xaeB`\x82"
)

def write_snapshot(idx: int):
    filename = f"snapshot_{idx:04d}.png"
    path = os.path.join(SNAP_DIR, filename)
    with open(path, "wb") as f:
        f.write(PNG_1x1)
    return filename

def write_alert(event_type: str, track_id: int):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {event_type} - ID {track_id}\n"
    with open(ALERT_FILE, "a") as f:
        f.write(line)

def main():
    print("Detector started. Writing dummy alerts every 5 seconds.")
    idx = 1
    while True:
        fname = write_snapshot(idx)
        write_alert("INTRUSION", idx)
        print(f"Wrote alert and snapshot: {fname}")
        idx += 1
        time.sleep(5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Detector stopped by user")
