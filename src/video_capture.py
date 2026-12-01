import cv2


class VideoStream:
    def __init__(self, camera_index: int = 0, frame_width: int = 640):
        self.cap = cv2.VideoCapture(camera_index)
        self.frame_width = frame_width

        if not self.cap.isOpened():
            raise RuntimeError(
                f"Unable to open webcam at index {camera_index}. "
                "Check camera permissions or try camera_index=1."
            )

    def read(self):
        ret, frame = self.cap.read()
        if not ret or frame is None:
            return False, None

        # Maintain aspect ratio while resizing for faster landmark inference
        height, width = frame.shape[:2]
        scale = self.frame_width / float(width)
        new_height = int(height * scale)
        resized = cv2.resize(frame, (self.frame_width, new_height))
        return True, resized

    def release(self):
        if self.cap.isOpened():
            self.cap.release()