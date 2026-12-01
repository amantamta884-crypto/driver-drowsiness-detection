from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "shape_predictor_68_face_landmarks.dat"
ALARM_PATH = BASE_DIR / "assets" / "alarm.wav"
LOG_FILE_PATH = BASE_DIR / "logs" / "drowsiness_events.csv"

# Camera settings
CAMERA_INDEX = 0
FRAME_WIDTH = 640

# Drowsiness detection thresholds
EAR_THRESHOLD = 0.25          # Below this value indicates closed eyes
CONSECUTIVE_FRAMES = 20       # Number of consecutive frames to trigger alarm (~0.7-1.0 sec)

# Facial landmark indices (0-based indexing for dlib 68-point model)
RIGHT_EYE_START, RIGHT_EYE_END = 36, 42
LEFT_EYE_START, LEFT_EYE_END = 42, 48