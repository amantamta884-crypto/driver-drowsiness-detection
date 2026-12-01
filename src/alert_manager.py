import math
from pathlib import Path
import struct
import wave
import cv2
import numpy as np
import pygame


class AlertManager:
    def __init__(self, alarm_path: Path):
        self.alarm_path = alarm_path
        self._ensure_alarm_wav()
        pygame.mixer.init()
        self.alarm_sound = pygame.mixer.Sound(str(self.alarm_path))
        self.alarm_playing = False

    def _ensure_alarm_wav(self):
        """Synthesizes a 0.8-second 880 Hz double-beep WAV if no custom alarm exists."""
        if self.alarm_path.exists():
            return

        self.alarm_path.parent.mkdir(parents=True, exist_ok=True)
        sample_rate = 44100
        duration = 0.8
        frequency = 880.0
        n_samples = int(sample_rate * duration)

        with wave.open(str(self.alarm_path), "w") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)

            for i in range(n_samples):
                envelope = 1.0 if (i < n_samples * 0.4 or i > n_samples * 0.55) else 0.0
                sample = int(32767.0 * 0.7 * envelope * math.sin(2.0 * math.pi * frequency * i / sample_rate))
                wav_file.writeframesraw(struct.pack("<h", sample))

    def trigger_audio(self, active: bool):
        if active and not self.alarm_playing:
            self.alarm_sound.play(loops=-1)
            self.alarm_playing = True
        elif not active and self.alarm_playing:
            self.alarm_sound.stop()
            self.alarm_playing = False

    @staticmethod
    def draw_overlay(
        frame: np.ndarray,
        left_eye: np.ndarray,
        right_eye: np.ndarray,
        ear: float,
        closed_frames: int,
        is_drowsy: bool,
    ) -> np.ndarray:
        # Draw green eye contours
        cv2.drawContours(frame, [cv2.convexHull(left_eye)], -1, (0, 255, 0), 1)
        cv2.drawContours(frame, [cv2.convexHull(right_eye)], -1, (0, 255, 0), 1)

        # Status HUD
        status_text = "STATUS: DROWSY" if is_drowsy else "STATUS: ALERT"
        status_color = (0, 0, 255) if is_drowsy else (0, 255, 0)

        cv2.putText(frame, f"EAR: {ear:.2f}", (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"Closed Frames: {closed_frames}", (15, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 2)
        cv2.putText(frame, status_text, (15, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)

        # High-visibility warning banner
        if is_drowsy:
            h, w = frame.shape[:2]
            cv2.rectangle(frame, (0, h - 60), (w, h), (0, 0, 220), -1)
            cv2.putText(
                frame,
                "DROWSINESS ALERT! WAKE UP!",
                (int(w * 0.14), h - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.95,
                (255, 255, 255),
                3,
            )

        return frame

    def cleanup(self):
        self.trigger_audio(False)
        pygame.mixer.quit()