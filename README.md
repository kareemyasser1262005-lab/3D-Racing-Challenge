# 🏎️ 3D Racing Challenge

A 3D car racing game developed using **Python, Pygame, and OpenGL** as a Computer Graphics project.

## 🎮 Project Overview

3D Racing Challenge is an interactive 3D racing game where the player drives a Porsche car and competes against five AI-controlled opponent cars.

The race consists of three laps, with a total distance of 1500 meters.

The player can accelerate, brake, change lanes, avoid collisions, and use Nitro Boost to increase speed and compete for the best position.

## ✨ Features

- 3D Porsche car model.
- 3D racing environment with road lanes, trees, barriers, and street lights.
- Smooth player movement and lane changing.
- Acceleration and braking system.
- Nitro Boost with sound and visual effects.
- Five AI opponent cars.
- Dynamic opponent speed adjustment.
- AI lane-changing behavior.
- Collision detection and camera shake.
- Live speed, distance, time, and race position display.
- Countdown, pause, restart, and finish screens.
- Three-lap racing system.

## 🛠️ Technologies Used

- Python
- Pygame
- PyOpenGL
- Trimesh
- NumPy
- Pillow
- SciPy

## 🎮 Controls

| Key | Action |
|---|---|
| ENTER | Start the race |
| UP Arrow | Accelerate |
| DOWN Arrow | Brake |
| A | Move left |
| D | Move right |
| SPACE | Activate Nitro |
| P | Pause the game |
| R | Restart the race |

## 🧠 AI Opponent System

The game includes five opponent cars controlled by a rule-based AI system.

Each opponent starts with a different speed. Their speeds are adjusted according to their distance from the player.

The opponents can also detect slower cars ahead and attempt to change lanes when an adjacent lane is available.

## 🏁 Race Information

- Number of opponents: 5
- Number of laps: 3
- Lap distance: 500 meters
- Total race distance: 1500 meters
- Maximum player speed with Nitro: 280 km/h

## 📂 Project Structure

```text
3D-Racing-Challenge/
│
├── main.py
├── car_model.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── models/
│   └── Porsche model (.glb)
│
├── sounds/
│   ├── Boost-start.ogg
│   ├── Boost-loop.ogg
│   ├── Boost-end.ogg
│   └── engine_cruise_loop.ogg
│
└── media/
    └── gameplay.mp4
```

## ⚙️ Installation

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in the terminal.
4. Install the required libraries:

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Run the following command from the project directory:

```bash
python main.py
```


## Gameplay Demo

[Click here to watch the gameplay video](media/gameplay.mp4)

## 📚 Computer Graphics Concepts

This project demonstrates several Computer Graphics concepts, including:

- 3D transformations: Translation, Rotation, and Scaling.
- Perspective projection.
- 3D rendering.
- Textures and materials.
- Camera positioning.
- Depth testing.
- Animation.
- Lighting and fog effects.

## 🎓 Project Purpose

The main goal of this project is to apply Computer Graphics concepts in a practical 3D game while combining rendering, animation, user interaction, sound effects, and rule-based AI.

