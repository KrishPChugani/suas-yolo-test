from ultralytics import YOLO
import cv2

# loads a small pretrained model automatically on first run (downloads ~6MB)
model = YOLO('yolo11n.pt')

# 0 = default webcam. if you have multiple cameras, try 1, 2, etc.
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Couldn't open webcam - check camera permissions for Terminal/your IDE in System Settings > Privacy & Security > Camera")
    exit()

print("Running - press 'q' in the video window to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    results = model.predict(source=frame, conf=0.5, verbose=False)

    annotated_frame = results[0].plot()  # draws boxes + labels for you

    cv2.imshow('YOLO Test - press q to quit', annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()