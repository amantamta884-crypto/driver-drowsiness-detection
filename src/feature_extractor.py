import numpy as np
from src.config import (
    LEFT_EYE_END,
    LEFT_EYE_START,
    RIGHT_EYE_END,
    RIGHT_EYE_START,
)


class EyeFeatureExtractor:
    @staticmethod
    def compute_ear(eye: np.ndarray) -> float:
        # Vertical distances between upper and lower eyelid landmarks
        vertical_1 = np.linalg.norm(eye[1] - eye[5])
        vertical_2 = np.linalg.norm(eye[2] - eye[4])

        # Horizontal distance between eye corners
        horizontal = np.linalg.norm(eye[0] - eye[3])

        if horizontal == 0:
            return 0.0

        return float((vertical_1 + vertical_2) / (2.0 * horizontal))

    def extract(self, landmarks: np.ndarray) -> dict:
        right_eye = landmarks[RIGHT_EYE_START:RIGHT_EYE_END]
        left_eye = landmarks[LEFT_EYE_START:LEFT_EYE_END]

        right_ear = self.compute_ear(right_eye)
        left_ear = self.compute_ear(left_eye)
        avg_ear = (left_ear + right_ear) / 2.0

        return {
            "left_eye": left_eye,
            "right_eye": right_eye,
            "left_ear": left_ear,
            "right_ear": right_ear,
            "avg_ear": avg_ear,
        }