
# 🎮 2048 Game

A Python-based implementation of the classic 2048 puzzle game, built with Pygame.

Combine matching numbered tiles, reach higher values, beat your personal records, and compete for a place on the leaderboard!

## ✨ Features

- **Smooth Tile Animations:** Animated tile movements in all four directions.
- **Tile Merging:** Combine matching tiles to create higher values.
- **Player Profiles:** Enter your name before starting a game.
- **Personal High Score:** Keep track of your best score.
- **Leaderboard:** View the top players ranked by their highest scores.
- **Persistent Data:** Save player scores using JSON.
- **Confetti Animation:** Celebrate reaching new tile milestones!
- **Restart Option:** Restart the game using the Restart button or the `R` key.
- **Game Over Detection:** Automatically detect when no more moves are possible.

## 🛠️ Technologies

- Python
- Pygame
- JSON

## 📁 Project Structure

```text
2048-game/
│
├── main.py              # Main game logic and interface
├── settings.py          # Game settings, dimensions, and colors
├── leaderboard.py       # Player scores and leaderboard management
├── leaderboard.json     # Saved player records (created automatically)
│
└── requirements.txt     # Project dependencies
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/2048-game.git
```

### 2. Navigate to the project folder

```bash
cd 2048-game
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Start the game with:

```bash
python main.py
```

Enter your player name and click **START GAME** to begin!

## 🎯 Controls

| Key / Action | Function |
|---|---|
| ↑ | Move tiles up |
| ↓ | Move tiles down |
| ← | Move tiles left |
| → | Move tiles right |
| R | Restart the game |
| Mouse Click | Use the Restart button |

## 🏆 Leaderboard

The game stores player records in a JSON file.

- Each player has a personal high score.
- Returning players can view their previous best score.
- The leaderboard ranks players by their highest scores.
- Records remain saved between game sessions.

## 🎉 Milestone Celebration

Reach a new tile milestone and enjoy a colorful confetti animation!

## 🚀 Future Improvements

- Add sound effects and background music.
- Improve the visual design and user interface.
- Add more animation effects.
- Introduce additional game modes.

---

**Built with Python and Pygame ❤️**
