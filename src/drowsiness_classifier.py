import time


class DrowsinessClassifier:
    def __init__(self, ear_threshold: float = 0.25, consecutive_frames: int = 20):
        self.ear_threshold = ear_threshold
        self.consecutive_frames = consecutive_frames
        self.closed_frame_counter = 0
        self.is_drowsy = False
        self.drowsy_start_time = None
        self.min_ear_in_event = 1.0

    def update(self, ear: float) -> dict:
        completed_event = None

        if ear < self.ear_threshold:
            self.closed_frame_counter += 1
            self.min_ear_in_event = min(self.min_ear_in_event, ear)

            if self.closed_frame_counter >= self.consecutive_frames and not self.is_drowsy:
                self.is_drowsy = True
                self.drowsy_start_time = time.time()
        else:
            if self.is_drowsy and self.drowsy_start_time is not None:
                duration = round(time.time() - self.drowsy_start_time, 2)
                completed_event = {
                    "duration_sec": duration,
                    "min_ear": round(self.min_ear_in_event, 3),
                }

            self.closed_frame_counter = 0
            self.is_drowsy = False
            self.drowsy_start_time = None
            self.min_ear_in_event = 1.0

        return {
            "is_drowsy": self.is_drowsy,
            "closed_frames": self.closed_frame_counter,
            "completed_event": completed_event,
        }