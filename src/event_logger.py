import csv
from datetime import datetime
from pathlib import Path


class EventLogger:
    def __init__(self, log_path: Path):
        self.log_path = log_path
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        self.event_count = 0

        if not self.log_path.exists():
            with open(self.log_path, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["event_id", "timestamp", "event_type", "duration_sec", "min_ear"])

    def log_event(self, duration_sec: float, min_ear: float):
        self.event_count += 1
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_path, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([self.event_count, timestamp, "DROWSINESS_DETECTED", duration_sec, min_ear])
        print(f"[LOG] Event #{self.event_count} at {timestamp} | Duration: {duration_sec}s | Min EAR: {min_ear}")