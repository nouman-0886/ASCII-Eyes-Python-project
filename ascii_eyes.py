
import cv2
import numpy as np
import tkinter as tk
import sys
from pathlib import Path

ASCII_CHARS = " .,:;irsXA253hMHGS#9B&@"

WIDTH = 110
FONT_SIZE = 9
FPS = 30

BG = "#050514"
FG = "#f0dccd"


def convert_to_ascii(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    height, width = gray.shape
    new_height = max(1, int(height / width * WIDTH * 0.48))

    resized = cv2.resize(gray, (WIDTH, new_height))

    pixels = resized.flatten()

    result = ""

    for pixel in pixels:
        index = int(pixel / 255 * (len(ASCII_CHARS) - 1))
        result += ASCII_CHARS[index]

    lines = [
        result[i:i + WIDTH]
        for i in range(0, len(result), WIDTH)
    ]

    return "\n".join(lines)


class ASCIIPlayer:

    def __init__(self, root, video_path):
        self.root = root
        self.root.title("ASCII Eyes Animation")
        self.root.configure(bg=BG)

        self.cap = cv2.VideoCapture(video_path)

        if not self.cap.isOpened():
            raise RuntimeError("Cannot open video.")

        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        if not self.fps or self.fps <= 1:
            self.fps = FPS

        self.delay = max(1, int(1000 / self.fps))

        self.label = tk.Label(
            root,
            text="",
            font=("Consolas", FONT_SIZE),
            fg=FG,
            bg=BG,
            justify="center"
        )

        self.label.pack(expand=True, padx=15, pady=15)

        self.paused = False
        self.running = True

        self.root.bind("<space>", self.toggle_pause)
        self.root.bind("<Escape>", self.close)
        self.root.bind("r", self.restart)
        self.root.protocol("WM_DELETE_WINDOW", self.close)

        self.update_frame()

    def update_frame(self):

        if not self.running or self.paused:
            return

        success, frame = self.cap.read()

        if not success:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            self.root.after(1, self.update_frame)
            return

        ascii_frame = convert_to_ascii(frame)

        self.label.config(text=ascii_frame)

        self.root.after(self.delay, self.update_frame)

    def toggle_pause(self, event=None):
        self.paused = not self.paused

        if not self.paused:
            self.update_frame()

    def restart(self, event=None):
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

        if not self.paused:
            self.update_frame()

    def close(self, event=None):
        self.running = False
        self.cap.release()
        self.root.destroy()


if __name__ == "__main__":

    video_path = sys.argv[1] if len(sys.argv) > 1 else "eyes.mp4"

    if not Path(video_path).is_file():
        print("Video not found:", video_path)
        sys.exit(1)

    root = tk.Tk()

    try:
        player = ASCIIPlayer(root, video_path)
        root.mainloop()

    except Exception as error:
        print("Error:", error)
        root.destroy()
