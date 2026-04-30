from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

img = cv2.imread("test.jpg")  # use any image
results = model(img)

results[0].show()
