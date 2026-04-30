from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from fastapi.staticfiles import StaticFiles

# Create snapshots and logs folders if missing (ensures StaticFiles works)
os.makedirs("snapshots", exist_ok=True)
os.makedirs("logs", exist_ok=True)

app = FastAPI()
# Mount static snapshots directory (served at /snapshots/*)
app.mount("/snapshots", StaticFiles(directory="snapshots"), name="snapshots")

# Allow React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# API: Get Logs
# -------------------------
@app.get("/logs")
def get_logs():
    log_file = os.path.join("logs", "alerts.txt")

    if not os.path.exists(log_file):
        return []

    with open(log_file, "r") as f:
        lines = f.readlines()

    data = []
    for line in lines:
        parts = line.strip().split("] ")
        timestamp = parts[0].replace("[", "")
        event_info = parts[1]

        event_type, id_part = event_info.split(" - ")
        track_id = id_part.replace("ID ", "")

        data.append({
            "time": timestamp,
            "event": event_type,
            "id": track_id
        })

    return data

# -------------------------
# API: Get Snapshots
# -------------------------
@app.get("/snapshots")
def get_snapshots():
    folder = "snapshots"
    if not os.path.exists(folder):
        return []

    # return list of files (images) sorted by modified time
    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    files.sort(key=lambda x: os.path.getmtime(os.path.join(folder, x)), reverse=True)
    return files