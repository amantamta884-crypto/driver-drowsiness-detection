from pathlib import Path
import cv2
import dlib
import numpy as np


class FacialLandmarkDetector:
    def __init__(self, model_path: Path):
        if not model_path.exists():
            raise FileNotFoundError(
                f"Landmark model not found at {model_path}. "
                "Download shape_predictor_68_face_landmarks.dat into models/."
            )
        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor(str(model_path))

    def detect(self, frame: np.ndarray) -> list[np.ndarray]:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.detector(gray, 0)
        landmarks_list = []

        for face in faces:
            shape = self.predictor(gray, face)
            coords = np.array(
                [(shape.part(i).x, shape.part(i).y) for i in range(68)],
                dtype=np.int32,
            )
            landmarks_list.append(coords)

        return landmarks_list