import cv2
from src.alert_manager import AlertManager
from src.config import (
    ALARM_PATH,
    CAMERA_INDEX,
    CONSECUTIVE_FRAMES,
    EAR_THRESHOLD,
    FRAME_WIDTH,
    LOG_FILE_PATH,
    MODEL_PATH,
)
from src.drowsiness_classifier import DrowsinessClassifier
from src.event_logger import EventLogger
from src.feature_extractor import EyeFeatureExtractor
from src.landmark_detector import FacialLandmarkDetector
from src.video_capture import VideoStream


def main():
    print("Initializing Driver Drowsiness Detection System...")
    stream = VideoStream(camera_index=CAMERA_INDEX, frame_width=FRAME_WIDTH)
    detector = FacialLandmarkDetector(model_path=MODEL_PATH)
    extractor = EyeFeatureExtractor()
    classifier = DrowsinessClassifier(
        ear_threshold=EAR_THRESHOLD,
        consecutive_frames=CONSECUTIVE_FRAMES,
    )
    alerts = AlertManager(alarm_path=ALARM_PATH)
    logger = EventLogger(log_path=LOG_FILE_PATH)

    print("System active. Press 'q' in the video window to exit.")

    try:
        while True:
            ret, frame = stream.read()
            if not ret:
                print("Failed to grab frame from webcam.")
                break

            faces_landmarks = detector.detect(frame)

            if faces_landmarks:
                # Track primary driver face (largest bounding span)
                primary_landmarks = max(
                    faces_landmarks,
                    key=lambda pts: pts[:, 0].max() - pts[:, 0].min(),
                )
                features = extractor.extract(primary_landmarks)
                decision = classifier.update(features["avg_ear"])

                alerts.trigger_audio(decision["is_drowsy"])
                frame = alerts.draw_overlay(
                    frame=frame,
                    left_eye=features["left_eye"],
                    right_eye=features["right_eye"],
                    ear=features["avg_ear"],
                    closed_frames=decision["closed_frames"],
                    is_drowsy=decision["is_drowsy"],
                )

                if decision["completed_event"] is not None:
                    logger.log_event(
                        duration_sec=decision["completed_event"]["duration_sec"],
                        min_ear=decision["completed_event"]["min_ear"],
                    )
            else:
                alerts.trigger_audio(False)
                cv2.putText(
                    frame,
                    "NO FACE DETECTED",
                    (15, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 215, 255),
                    2,
                )

            cv2.imshow("Driver Drowsiness Detection System", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        alerts.cleanup()
        stream.release()
        cv2.destroyAllWindows()
        print("System shut down cleanly.")


if __name__ == "__main__":
    main()