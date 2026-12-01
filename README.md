# Real-Time Driver Drowsiness Detection System

A modular computer vision pipeline built with **Python**, **OpenCV**, and **dlib** that monitors driver alertness in real time using Eye Aspect Ratio (EAR) thresholds, audio/visual warnings, and CSV fatigue event logging.

## Architecture
- `src/video_capture.py`: Webcam stream capture and frame resizing
- `src/landmark_detector.py`: 68-point facial landmark extraction via `dlib`
- `src/feature_extractor.py`: Eye Aspect Ratio (EAR) computation
- `src/drowsiness_classifier.py`: Consecutive-frame threshold state machine
- `src/alert_manager.py`: Asynchronous audio alarm and HUD warning overlay
- `src/event_logger.py`: Timestamped CSV fatigue event logging

## Setup & Usage
1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
2. Download the dlib 68-point facial landmark model into models/:
    curl -L -o models/shape_predictor_68_face_landmarks.dat [https://huggingface.co/matt3ounstable/dlib_predictor_recognition/resolve/main/shape_predictor_68_face_landmarks.dat](https://huggingface.co/matt3ounstable/dlib_predictor_recognition/resolve/main/shape_predictor_68_face_landmarks.dat)
3. Run the application:
    python main.py