import cv2
import os
import csv
from datetime import datetime
from database import create_database, save_attendance

create_database()

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("models/trainer.yml")

detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

users = {
    1: "Sridhar"
}

os.makedirs("reports", exist_ok=True)

report = "reports/attendance.csv"


def mark_attendance(user_id, name):

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    if os.path.exists(report):
        with open(report, "r", newline="") as file:
            for row in csv.DictReader(file):
                if row["ID"] == str(user_id) and row["Date"] == date:
                    return

    new_file = (
        not os.path.exists(report)
        or os.path.getsize(report) == 0
    )

    with open(report, "a", newline="") as file:

        writer = csv.writer(file)

        if new_file:
            writer.writerow(
                ["ID", "Name", "Date", "Time", "Status"]
            )

        writer.writerow(
            [user_id, name, date, time, "Present"]
        )

    save_attendance(user_id, name)
    print(f"Attendance Marked: {name}")


camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise SystemExit("Camera not available")

try:
    while True:

        ret, frame = camera.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            frame, cv2.COLOR_BGR2GRAY
        )

        faces = detector.detectMultiScale(
            gray, 1.3, 5
        )

        for x, y, w, h in faces:

            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (200, 200))

            user_id, distance = recognizer.predict(face)

            if distance < 60 and user_id in users:

                name = users[user_id]
                color = (0, 255, 0)

                mark_attendance(user_id, name)
                save_attendance(user_id, name)

                label = f"{name} - Present"

            else:
                label = "Unknown"
                color = (0, 0, 255)

            cv2.rectangle(
                frame, (x, y), (x+w, y+h),
                color, 2
            )

            cv2.putText(
                frame, label,
                (x, max(y-10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, color, 2
            )

        cv2.imshow("FACE ID - Smart Attendance", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()