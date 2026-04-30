import cv2
import time
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

# -----------------------------
# Simple Tracker (Basic)
# -----------------------------
class Tracker:
    def __init__(self):
        self.objects = {}
        self.next_id = 0

    def update(self, detections):
        new_objects = {}
        for (cx, cy) in detections:
            new_objects[self.next_id] = (cx, cy)
            self.next_id += 1
        self.objects = new_objects
        return self.objects

# -----------------------------
# Setup
# -----------------------------
model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)

tracker = Tracker()

# Restricted zone (x1, y1, x2, y2)
zone = (150, 100, 450, 400)

# Loitering settings
loitering_time = {}
LOITER_THRESHOLD = 10  # seconds

# -----------------------------
# Main Loop
# -----------------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    start_time = time.time()

    # Draw restricted zone
    zx1, zy1, zx2, zy2 = zone
    cv2.rectangle(frame, (zx1, zy1), (zx2, zy2), (255, 0, 0), 2)
    cv2.putText(frame, "Restricted Area", (zx1, zy1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

    results = model(frame, stream=True)

    centers = []

    # -----------------------------
    # Detection
    # -----------------------------
    detections = []

for r in results:
    for box in r.boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])

        if cls == 0 and conf > 0.5:
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            w = x2 - x1
            h = y2 - y1

            detections.append(([x1, y1, w, h], conf, 'person'))

    # -----------------------------
    # Tracking
    # -----------------------------
    objects = tracker.update(centers)

    current_time = time.time()

    for obj_id, (cx, cy) in objects.items():

        # Assign time if new object
        if obj_id not in loitering_time:
            loitering_time[obj_id] = current_time

        duration = current_time - loitering_time[obj_id]

        # Draw ID
        cv2.putText(frame, f"ID {obj_id}", (cx, cy - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Show time
        cv2.putText(frame, f"{int(duration)}s", (cx, cy + 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)

        # -----------------------------
        # Intrusion Detection
        # -----------------------------
        if zx1 < cx < zx2 and zy1 < cy < zy2:
            cv2.putText(frame, "INTRUSION ALERT!", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1,
                        (0, 0, 255), 3)

            # -----------------------------
            # Loitering Detection (only inside zone)
            # -----------------------------
            if duration > LOITER_THRESHOLD:
                cv2.putText(frame, f"LOITERING ID {obj_id}",
                            (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0, 165, 255), 2)
        else:
            # Reset timer if person leaves zone
            loitering_time[obj_id] = current_time

    # -----------------------------
    # FPS Display
    # -----------------------------
    fps = 1 / (time.time() - start_time)
    cv2.putText(frame, f"FPS: {int(fps)}", (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    # Show output
    cv2.imshow("Intelligent Surveillance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()