# ASCII Eyes — Python project

This project converts a video into animated ASCII art in a desktop window, using
Python, OpenCV, NumPy and Pygame. It follows the main approach visible in the
Instagram screen recording: a character ramp, fixed ASCII width, dark navy
background, warm character color, automatic content crop, and optional holding
of the last frame during black flashes.

## 1. Requirements

- Python 3.10 or newer
- Windows, macOS or Linux
- A video file (`.mp4`, `.mov`, `.avi`, etc.) showing the eyes/subject

## 2. Install

Open PowerShell or a terminal in this folder:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

Install packages:

```bash
python -m pip install -r requirements.txt
```

## 3. Add your video

Copy your own video into this folder and rename it:

```text
eyes.mp4
```

The supplied Instagram screen recording is only a reference; it is not the
eye source video. You need to provide a separate video of the eyes/subject.

## 4. Run

```bash
python ascii_eyes.py
```

Or specify a different video path:

```bash
python ascii_eyes.py "D:\Videos\my_eyes_video.mp4"
```

## 5. Controls

- `Space` — pause / resume
- `R` — restart the animation
- `Esc` or `Q` — quit

## 6. Customize

Open `ascii_eyes.py` and edit the SETTINGS section near the top:

- `COLS`: more columns = finer detail, but a wider window
- `FONT_SIZE`: character size
- `BG`: background RGB color
- `INK`: ASCII character RGB color
- `INTRO`: duration of the character draw-in effect
- `RAMP`: characters from dark to bright
- `HIDE_BLACKOUTS`: hold the last non-black frame during dark flashes

## Notes

- The first run preprocesses the video, so longer videos take more time and RAM.
- A short, high-contrast video with the eyes clearly visible gives the best result.
- The automatic crop finds the overall non-black content bounds. If the source
  video has a bright border or unrelated bright objects, crop the source video
  first for a tighter result.
