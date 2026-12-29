#  2048 Game
A classic **2048 puzzle game** made with Python and Pygame.

It has tile moves, a leaderboard that stays between plays, your own high scores saved and a celebration when you hit milestones.

The background is a warm cream color. Buttons and borders are brown. The tiles show numbers in bright colors.



##  Features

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
  

##  Controls

| Key | Action |
|---|---|
| ↑ | Move tiles up |
| ↓ | Move tiles down |
| ← | Move tiles left |
| → | Move tiles right |
| R | Restart game |

You can also click on the Restart button in the game window.

## 🖼️ Screenshots
<div align="center">
  <img src="assets/gameplay1.png" width="48%" />
  <img src="assets/gameplay2.png" width="48%" />
  <br>
  <img src="assets/gameplay3.png" width="48%" />
  <img src="assets/gameplay4.png" width="48%" />
</div>



##  Project Structure

```text
2048/
│
├── main.py
├── settings.py
├── leaderboard.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│   ├── gameplay1.png
│   ├── gameplay2.png
│   ├── gameplay3.png
│   ├── gameplay4.png
│
└── leaderboard.json
```

##  Installation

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
pip install -r requirements.txt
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




