import cv2
import time
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

import os
from datetime import datetime

# Create logs folder
os.makedirs("logs", exist_ok=True)

log_file = "logs/alerts.txt"

def log_event(event_type, track_id):
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_msg = f"[{time_now}] {event_type} - ID {track_id}\n"

    with open(log_file, "a") as f:
        f.write(log_msg)
        

model = YOLO("yolov8n.pt")
tracker = DeepSort(max_age=30)

cap = cv2.VideoCapture(0)

zone = (150, 100, 450, 400)
loitering_time = {}
LOITER_THRESHOLD = 10

while True:
    ret, frame = cap.read()
    if not ret:
        break

    start_time = time.time()

    zx1, zy1, zx2, zy2 = zone
    cv2.rectangle(frame, (zx1, zy1), (zx2, zy2),
                  (255, 0, 0), 2)

    results = model(frame, stream=True)

    detections = []

    # YOLO detections
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])

            if cls == 0 and conf > 0.5:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                w, h = x2 - x1, y2 - y1

                detections.append(([x1, y1, w, h], conf, 'person'))

    # Deep SORT tracking
    tracks = tracker.update_tracks(detections, frame=frame)

    current_time = time.time()

    for track in tracks:
        if not track.is_confirmed():
            continue

        track_id = track.track_id
        l, t, w, h = map(int, track.to_ltrb())

        cx = int(l + w / 2)
        cy = int(t + h / 2)

        # Draw box
        cv2.rectangle(frame, (l, t), (l + w, t + h),
                      (0, 255, 0), 2)

        # Draw ID
        cv2.putText(frame, f"ID {track_id}",
                    (l, t - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 255, 0), 2)

        # Intrusion
        if zx1 < cx < zx2 and zy1 < cy < zy2:
            cv2.putText(frame, "INTRUSION ALERT!",
                        (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 0, 255), 3)

            # Loitering logic
            if track_id not in loitering_time:
                loitering_time[track_id] = current_time

            duration = current_time - loitering_time[track_id]

            cv2.putText(frame, f"{int(duration)}s",
                        (cx, cy + 20),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5, (255, 255, 0), 2)

            if duration > LOITER_THRESHOLD:
                cv2.putText(frame,
                            f"LOITERING ID {track_id}",
                            (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0, 165, 255), 2)
        else:
            loitering_time[track_id] = current_time

    fps = 1 / (time.time() - start_time)
    cv2.putText(frame, f"FPS: {int(fps)}",
                (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 0), 2)

    cv2.imshow("Deep SORT Surveillance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
