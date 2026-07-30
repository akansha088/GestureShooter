# 🎮 Gesture Shooter

A **gesture-controlled 2D space shooter game** built using **Python, Pygame, OpenCV, and MediaPipe**. Instead of using a keyboard or mouse, the player controls the spaceship with **hand gestures** detected through a webcam.

---

## 📌 Features

- 🖐️ Real-time hand tracking using MediaPipe
- 🚀 Gesture-controlled spaceship movement
- 🔫 Shoot lasers by raising your index finger
- ☄️ Randomly generated meteors with different sizes
- 💥 Explosion animation on successful hits
- 🎯 Score tracking system
- ❤️ Lives system
- 🔄 Game Over and Restart functionality
- 🎨 Background and sprite-based graphics using Kenney Assets

---

## 🛠️ Tech Stack

- **Python**
- **Pygame**
- **OpenCV**
- **MediaPipe**
- **Computer Vision**

---

## 📂 Project Structure

```
GestureGame/
│
├── assets/
│   ├── playerShip1_blue.png
│   ├── meteorBrown_big3.png
│   ├── meteorGrey_big1.png
│   ├── laserBlue01.png
│   ├── explosion07.png
│   └── purple.png
│
├── game.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/GestureShooter.git
cd GestureShooter
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install pygame opencv-python mediapipe
```

---

## ▶️ Run the Game

```bash
python game.py
```

---

## 🎮 Controls

| Gesture | Action |
|---------|--------|
| Move hand left/right | Move spaceship |
| Raise index finger | Fire laser |
| Press **R** | Restart after Game Over |
| Press **Q** | Quit the game |

---

## 🧠 How It Works

1. OpenCV captures live webcam video.
2. MediaPipe detects 21 hand landmarks.
3. The x-coordinate of the index finger controls the spaceship.
4. Raising the index finger fires a laser.
5. Meteors spawn at random positions and sizes.
6. Bullet collisions destroy meteors and increase the score.
7. Missing meteors reduces player lives.
8. The game ends when all lives are lost.

---

## 📷 Gameplay Flow

```
Start Game
      │
      ▼
Open Webcam
      │
      ▼
Detect Hand
      │
      ▼
Move Spaceship
      │
      ▼
Raise Index Finger
      │
      ▼
Shoot Laser
      │
      ▼
Destroy Meteors
      │
      ▼
Increase Score
      │
      ▼
Lose Lives if Meteors Escape
      │
      ▼
Game Over
      │
      ▼
Press R to Restart
```

---

## 🚀 Future Improvements

- 🔊 Sound effects and background music
- 👾 Boss enemies
- ⚡ Power-ups (Shield, Rapid Fire, Double Bullets)
- 🏆 High score system
- 🎯 Multiple difficulty levels
- 🌍 Full-screen mode
- 🎮 Pause menu
- 💾 Save high scores

---

## 📸 Screenshots

Add screenshots of your gameplay here.

Example:

```
screenshots/
├── gameplay.png
├── explosion.png
└── gameover.png
```

---

## 👩‍💻 Author

**Akansha Yelle**

- GitHub: https://github.com/akansha088
- LinkedIn: https://www.linkedin.com/in/akansha-yelle-86a340292/

---

## 📄 License

This project is developed for educational and learning purposes.