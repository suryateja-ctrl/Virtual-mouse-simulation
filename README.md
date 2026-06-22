# Gesture Controlled Virtual Mouse 🖱️✋

A gesture-controlled virtual mouse that enables touchless human-computer interaction using **hand gestures** and **voice commands**. No additional hardware required — just your webcam and microphone.

Built with state-of-the-art Machine Learning and Computer Vision algorithms powered by **MediaPipe** and **OpenCV**.

---

## ✨ Features

### 🤚 Hand Gesture Control (MediaPipe Mode)
| Gesture | Action |
|---|---|
| ✌️ V Gesture (index + middle fingers) | Move cursor |
| 🖕 Middle finger only | Left click |
| ☝️ Index finger only | Right click |
| ✌️ Index + Middle close together | Double click |
| 🤏 Pinch — Right hand | Volume control |
| 🤏 Pinch — Left hand | Brightness control |
| 🤙 Pinky only | Screenshot |
| ✊ Fist | No action / Stop drag |

### 🧤 Glove Tracking Mode
- Track a colored glove (default: blue) using HSV color filtering
- Interactive calibration tool to detect any glove color
- Manual HSV tuning via trackbars

### 🎤 Voice Assistant
| Command | Action |
|---|---|
| "launch/open \<app\>" | Open an application |
| "search/google \<query\>" | Google search |
| "copy", "paste", "undo", "redo" | Clipboard operations |
| "volume up/down/mute" | Audio control |
| "brightness up/down" | Display brightness |
| "screenshot" | Capture screen |
| "scroll up/down" | Mouse scroll |
| "close/minimize/maximize" | Window management |
| "type \<text\>" | Type arbitrary text |
| "sleep" / "wake up" | Pause/resume gestures |
| "exit" / "quit" | Exit application |

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| [MediaPipe](https://mediapipe.dev/) | Hand landmark detection (21-point model) |
| [OpenCV](https://opencv.org/) | Video capture & image processing |
| [PyAutoGUI](https://pyautogui.readthedocs.io/) | Mouse/keyboard automation |
| [Pycaw](https://github.com/AndreMiras/pycaw) | Windows audio/volume control |
| [screen-brightness-control](https://pypi.org/project/screen-brightness-control/) | Display brightness control |
| [pyttsx3](https://pypi.org/project/pyttsx3/) | Offline text-to-speech |
| [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) | Voice command recognition |

---

## 📋 Prerequisites

- **Python 3.8+**
- **Windows OS** (pycaw requires Windows Core Audio)
- Webcam
- Microphone (for voice assistant)

---

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/gesture-controlled-mouse.git
   cd gesture-controlled-mouse
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   > **Note**: PyAudio may require additional setup on Windows. If `pip install PyAudio` fails, download the `.whl` file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install it manually.

---

## 📖 Usage

### Hand Mode (Default)
```bash
python Gesture_Controller.py
```

**Options:**
```
--camera, -c      Camera index (default: 0)
--no-voice        Disable voice assistant
--smoothing       Cursor smoothing factor (default: 5)
--detection-confidence  MediaPipe detection confidence (default: 0.7)
--tracking-confidence   MediaPipe tracking confidence (default: 0.7)
```

### Glove Mode
```bash
python Gesture_Controller_Glove.py
```

**Options:**
```
--camera, -c      Camera index (default: 0)
--no-voice        Disable voice assistant
--calibrate       Run interactive color calibration first
--trackbars       Show HSV trackbars for manual tuning
--smoothing       Cursor smoothing factor (default: 5)
```

### Keyboard Controls (During Runtime)
| Key | Action |
|---|---|
| `Q` | Quit the application |
| `V` | Toggle voice assistant |
| `P` | Pause/resume gesture detection |

---

## 🏗️ Project Structure

```
guesture/
├── protos.py                   # Gesture enums & configuration constants
├── requirements.txt            # Python dependencies
├── Gesture_Controller.py       # CLI entry point — Hand mode
├── Gesture_Controller_Glove.py # CLI entry point — Glove mode
├── README.md                   # This file
└── src/
    ├── __init__.py             # Package init
    ├── app.py                  # Main application orchestrator
    ├── hand_tracker.py         # MediaPipe hand detection wrapper
    ├── gesture_classifier.py   # Gesture recognition from landmarks
    ├── controller.py           # Action executor (mouse, volume, etc.)
    ├── glove_tracker.py        # HSV color-based glove tracking
    └── voice_assistant.py      # Voice command recognition & TTS
```

---

## 🔧 How It Works

### Hand Tracking Pipeline
```
Webcam → Frame Capture → Mirror Flip → MediaPipe Hand Detection
    → 21 Landmark Extraction → Finger State Analysis
    → Gesture Classification → Action Execution → Display
```

### Gesture Recognition Algorithm
1. **Finger State Detection**: Compares fingertip Y-coordinates with PIP joint Y-coordinates (thumb uses X-axis)
2. **Pinch Detection**: Calculates Euclidean distance between thumb and index tips with hysteresis thresholds
3. **Debouncing**: Majority voting over the last N frames prevents accidental triggers
4. **Cursor Smoothing**: Exponential moving average reduces jitter for precise control

### Coordinate Mapping
Camera coordinates (0–1) are mapped to screen coordinates with a configurable margin:
```
screen_x = interpolate(landmark_x, [margin, 1-margin], [0, screen_width])
```

---

## ⚙️ Configuration

All configuration constants are in [`protos.py`](protos.py) under the `Config` class:

| Setting | Default | Description |
|---|---|---|
| `SMOOTHING_FACTOR` | 5 | Cursor smoothing (3=responsive, 10=smooth) |
| `PINCH_THRESHOLD` | 40px | Distance for pinch detection |
| `CLICK_COOLDOWN_MS` | 400ms | Cooldown between clicks |
| `GESTURE_HOLD_FRAMES` | 3 | Frames before gesture activates |
| `FRAME_MARGIN` | 0.15 | Camera edge margin for cursor mapping |

---

## 📝 License

This project is for educational purposes. Feel free to use, modify, and distribute.

---

## 🙏 Acknowledgments

- [MediaPipe](https://mediapipe.dev/) by Google for the hand tracking ML pipeline
- [PyAutoGUI](https://pyautogui.readthedocs.io/) for mouse/keyboard automation
- [pycaw](https://github.com/AndreMiras/pycaw) for Windows audio control
