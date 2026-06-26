# Hand Gesture Blur Controller

<p align="center">
  <img src="https://files.catbox.moe/m0n6si.jpg" width="800">
</p>

Real-time hand gesture recognition using MediaPipe and OpenCV. This project detects simple hand gestures through a webcam and controls a live blur effect on the camera feed.

## Features

* Real-time hand tracking with MediaPipe
* Gesture recognition using hand landmarks
* Open Palm → Disable blur
* Fist → Enable blur
* Built-in debounce system for stable gesture detection
* Live FPS monitoring
* Webcam mirror mode
* Lightweight and beginner-friendly implementation

## Preview

![Preview](https://files.catbox.moe/m0n6si.jpg)

Direct image link:

https://files.catbox.moe/m0n6si.jpg

---

## How It Works

The application uses MediaPipe Hands to detect hand landmarks from a webcam feed.

The gesture recognition logic counts how many fingers are extended:

| Gesture   | Action   |
| --------- | -------- |
| Open Palm | Blur OFF |
| Fist      | Blur ON  |
| Others    | Ignored  |

A debounce mechanism is implemented to prevent accidental gesture switching caused by temporary tracking instability.

---

## Requirements

* Python 3.12 Recommended
* Webcam
* Windows, Linux, or macOS

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/hand-gesture-blur-controller.git
cd hand-gesture-blur-controller
```

### 2. Create Virtual Environment

```bash
py -3.12 -m venv venv
```

Activate:

Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

Windows CMD

```cmd
venv\Scripts\activate.bat
```

Linux / macOS

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install opencv-python mediapipe
```

---

## Run

```bash
python main.py
```

Press:

```text
q
```

to exit the application.

---

## Project Structure

```text
hand-gesture-blur-controller/
│
├── main.py
├── requirements.txt
├── README.md
└── screenshots/
```

---

## Gesture Logic

The application analyzes four fingers:

* Index
* Middle
* Ring
* Pinky

Recognition rules:

```text
4 fingers extended  -> Open Palm
0 fingers extended  -> Fist
Others              -> Unknown
```

The thumb is intentionally excluded to improve stability and reduce false detections.

---

## Dependencies

```text
opencv-python >= 4.9.0
mediapipe >= 0.10.9
```

---

## Technologies Used

* Python
* OpenCV
* MediaPipe

---

## Future Improvements

* Multi-hand support
* Custom gesture mapping
* Volume control integration
* Presentation controller
* Mouse control using hand tracking
* Face tracking integration

---

## License

This project is open-source and available under the MIT License.
