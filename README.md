# 🖐️ Hand Gesture Volume Control – Windows

A real-time computer vision application that allows users to control their Windows system volume using hand gestures without touching the keyboard or mouse.

## 🚀 Features

- Real-time hand detection using a webcam.
- Touchless system volume control.
- Thumb and index finger distance tracking.
- Hand landmark detection using MediaPipe.
- Real-time video processing using OpenCV.
- System volume adjustment using PyAutoGUI.
- Interactive Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Real-time image processing |
| MediaPipe | Hand landmark detection |
| PyAutoGUI | Windows volume control |
| NumPy | Numerical calculations |
| Streamlit | Web interface |
| Streamlit-WebRTC | Webcam streaming |

## 🧠 How It Works

1. The webcam captures live video.
2. OpenCV processes the video frames.
3. MediaPipe detects 21 hand landmarks.
4. The application identifies the thumb and index fingertips.
5. The distance between the fingertips is calculated.
6. The Windows system volume is adjusted according to the gesture.

## ✋ Gesture Controls

| Gesture | Action |
|---|---|
| Increase distance between thumb and index finger | Increase volume |
| Decrease distance between thumb and index finger | Decrease volume |

## 📂 Project Structure

```text
Hand_Gesture_Volume_Control/
├── Volume_Control.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/kuldeep-kumar-7197/Hand_Gesture_Volume_Control.git
cd Hand_Gesture_Volume_Control
```

### 2. Create a virtual environment

Python 3.12 is recommended.

```powershell
py -3.12 -m venv myenv
```

### 3. Activate the virtual environment

```powershell
.\myenv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install opencv-python mediapipe==0.10.14 pyautogui numpy streamlit streamlit-webrtc
```

## ▶️ Run the Application

### OpenCV desktop application

```bash
python Volume_Control.py
```

### Streamlit application

```bash
streamlit run app.py
```

Allow webcam access when requested.

## 💻 System Requirements

- Windows 10 or Windows 11
- Python 3.12 recommended
- Webcam
- 4 GB RAM or higher recommended
- No dedicated GPU required

## 🎯 Applications

- Touchless computer interaction
- Human-computer interaction (HCI)
- Smart multimedia controls
- Computer vision demonstrations
- Gesture-based automation

## 🔮 Future Enhancements

- Volume percentage display
- Gesture-based mute and unmute
- Screen brightness control
- Gesture-based media playback
- Enhanced gesture recognition
- Windows executable (.exe) support

## 👨‍💻 Author

**Kuldeep Kumar**

- BCA – Artificial Intelligence & Machine Learning
- Noida International University
- GitHub: https://github.com/kuldeep-kumar-7197

## ⭐ Support

If you find this project useful, consider giving it a star on GitHub!

---

Built with Python, Computer Vision and Artificial Intelligence.
