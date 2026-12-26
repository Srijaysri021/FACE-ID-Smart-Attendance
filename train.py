import cv2
import os
import numpy as np

dataset_path = "dataset"
faces = []
labels = []

for user_id in os.listdir(dataset_path):

    folder = os.path.join(dataset_path, user_id)

    if not os.path.isdir(folder):
        continue

    if not user_id.isdigit():
        continue

    for image_name in os.listdir(folder):

        image_path = os.path.join(folder, image_name)

        image = cv2.imread(
            image_path, cv2.IMREAD_GRAYSCALE
        )

        if image is not None:
            image = cv2.resize(image, (200, 200))
            faces.append(image)
            labels.append(int(user_id))

if not faces:
    raise SystemExit("No face images found!")

recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.train(
    faces,
    np.array(labels, dtype=np.int32)
)

os.makedirs("models", exist_ok=True)

recognizer.save("models/trainer.yml")

print("Model Training Successful!")
print(f"Total Images: {len(faces)}")
print(f"Total Users: {len(set(labels))}")