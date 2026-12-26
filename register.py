import cv2
import os
import time

user_id = input("Enter User ID: ").strip()

if not user_id.isdigit():
    raise SystemExit("Enter a numeric User ID")

folder = os.path.join("dataset", user_id)
os.makedirs(folder, exist_ok=True)

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise SystemExit("Camera not available")

count = 0
last_capture = 0

try:
    while count < 50:
        ret, frame = camera.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            frame, cv2.COLOR_BGR2GRAY
        )

        faces = face_detector.detectMultiScale(
            gray, 1.3, 5
        )

        if len(faces) == 1:
            x, y, w, h = faces[0]

            if time.time() - last_capture >= 0.3:
                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, (200, 200))

                filename = os.path.join(
                    folder, f"{count + 1}.jpg"
                )

                if cv2.imwrite(filename, face):
                    count += 1
                    last_capture = time.time()

            cv2.rectangle(
                frame, (x, y), (x+w, y+h),
                (180, 0, 255), 2
            )

        cv2.putText(
            frame, f"Captured: {count}/50",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (0, 255, 0), 2
        )

        cv2.imshow("FACE ID - Registration", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()

if count == 50:
    print("Face Registration Successful!")
else:
    print(f"Registration incomplete: {count}/50")