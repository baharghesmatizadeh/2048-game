# 🎮 2048 Game

A classic **2048 puzzle game** built with Python and Pygame, featuring smooth tile animations, a persistent leaderboard, personal high scores, and a milestone celebration system.

## ✨ Features

- **Classic 2048 Gameplay** – Combine matching numbered tiles to reach higher values.
- **Smooth Animations** – Tiles slide smoothly when moving and merging.
- **Score Tracking** – Track your current score and personal best.
- **Persistent Leaderboard** – Save the top 5 players and their highest scores.
- **Player Profiles** – Enter your name to track your individual progress.
- **High Score Celebration** – Get a confetti celebration and notification when you beat your previous personal best.
- **Tile Milestones** – Unlock tile values such as 2, 4, 8, 16, 32, 64, 128, 256, 512, and beyond.
- **Milestone Notifications** – Receive a popup when you unlock a new tile milestone.
- **First-Session Rewards** – Unlock milestones immediately during your first game session.
- **Persistent Progress** – Your high scores and unlocked milestones are saved between sessions.
- **Restart Option** – Restart your current game whenever you want.

## 🕹️ Controls

| Key | Action |
|---|---|
| ↑ | Move tiles up |
| ↓ | Move tiles down |
| ← | Move tiles left |
| → | Move tiles right |
| R | Restart game |

You can also click the Restart button in the game window.

## 🛠️ Technologies Used

- Python
- Pygame
- JSON
- Random
- Math

## 📁 Project Structure

```text
2048/
│
├── main.py
├── settings.py
├── leaderboard.py
├── leaderboard.json
└── README.md
```

**File descriptions:**

- `main.py` – Contains the game loop, gameplay mechanics, tile movement, animations, and celebration system.
- `settings.py` – Stores game dimensions, colors, tile sizes, and other configuration settings.
- `leaderboard.py` – Handles player scores, leaderboard data, game sessions, and unlocked milestones.
- `leaderboard.json` – Stores player progress and leaderboard data. It is generated automatically when the game saves data.

## 🚀 Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd 2048
```

### 3. Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Install Pygame

```bash
pip install pygame
```

### 5. Run the game

```bash
python main.py
```

##  Milestone & Celebration System

The game includes a milestone progression system alongside the traditional high-score system.

**High Score Celebration**

When a player exceeds their previous personal best, the game displays a `NEW HIGH SCORE!` notification and launches a confetti animation.

**Tile Milestones**

Players can unlock increasingly valuable tiles, starting from 2 and progressing through powers of two.

- During the first game session, new milestones unlock immediately.
- During later sessions, new milestones are saved as pending until the player beats their previous personal best.
- Once unlocked, milestones remain saved for future sessions.

##  Data Storage

Player information is stored locally in a JSON file.

The saved data includes:
- Player names
- Personal best scores
- Unlocked tile milestones
- Number of game sessions

This allows progress to persist even after closing the game.

##  Design

The game uses the classic 2048-inspired visual style, with a warm cream background, brown interface elements, and colored number tiles.

---

**Built with python and pygame.** 🐍