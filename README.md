# AI Sports Biomechanics Coach 🏋️‍♂️🤖

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-blue?style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-Multimedia-yellow?style=for-the-badge)

An AI-powered real-time sports coach that uses computer vision to analyze human biomechanics and provide immediate form correction feedback.

## 🌟 Key Features

- **Real-time Pose Estimation**: Uses YOLOv8-Pose to track 17 human keypoints at high FPS.
- **Biometric Math Engine**: Custom trigonometry module to calculate precise joint angles (e.g., knee flexion).
- **Visual Feedback HUD**: Real-time overlay showing joint angles with color-coded safety indicators (Green = Safe, Red = Warning).
- **Audio Correction**: Dynamic sound generation using `pygame` to alert the user when their form reaches a dangerous threshold.
- **No External Assets Needed**: All alert sounds are synthesized in-memory using `numpy`, making the project fully portable.

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/arhimonde/odoo-ai_sports_coach.git
cd odoo-ai_sports_coach
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Coach
```bash
python ai_coach.py
```

## 📐 How it works

The system monitors three specific keypoints on the right leg:
1. **Right Hip** (Index 12)
2. **Right Knee** (Index 14)
3. **Right Ankle** (Index 16)

Using the `math_utils.py` module, it calculates the interior angle of the knee. If the angle drops below **70 degrees** (indicating a deep squat that might be unsafe for beginners), the system:
- Changes the display text to **RED**.
- Triggers a **BEEP** sound via the audio mixer.

## 🛠️ Project Structure

- `ai_coach.py`: Main application loop and video processing.
- `math_utils.py`: Geometric calculation functions.
- `requirements.txt`: Python dependency list.

---
Developed for real-time sports performance monitoring and injury prevention.
