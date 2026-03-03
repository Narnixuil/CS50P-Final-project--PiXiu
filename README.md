# PiXiu — A Text-Based Virtual Pet Game

#### Video Demo:  https://youtu.be/ESgUit-rwpY

#### Description:

PiXiu is a text-based virtual pet game written in Python. Inspired by classic Tamagotchi-style games, PiXiu lets you raise a mythical Chinese creature called a **貔貅 (PiXiu)** — a legendary beast said to bring wealth and good fortune. Your goal is to help your PiXiu earn money, boost its IQ, and thrive in the world by working, eating, and learning.

The game runs entirely in the terminal and features save/load functionality, voice feedback (when audio hardware is available), and a simple but engaging progression system.

---

## Features

- **Name your PiXiu** — Give your creature a unique identity at the start of a new game.
- **Work for coins** — Choose from a variety of jobs. Higher-paying jobs require higher IQ, so plan accordingly.
- **Eat and grow smarter** — Spend your coins on food to boost your PiXiu's IQ and unlock better job opportunities.
- **Play for fun** — Play with your PiXiu for a small IQ boost.
- **Check your status** — View your current coins and IQ at any time.
- **Save and load** — Your progress is saved to a CSV file so you can pick up where you left off.
- **Voice feedback** — PiXiu speaks using text-to-speech when audio hardware is available.

---

## Requirements

- Python 3.10 or higher (required for `match`/`case` syntax)
- [pyttsx3](https://pypi.org/project/pyttsx3/) — for text-to-speech
- Standard library modules: `sys`, `time`, `csv`

Install dependencies with:

```bash
pip install pyttsx3
```

On Linux, you may also need to install `espeak-ng` for TTS support:

```bash
sudo apt install espeak-ng
```

> **Note:** Voice features require a working audio output device. In environments without sound hardware (such as cloud servers or WSL), the game will still run normally — voice output is silently skipped.

---

## How to Run

```bash
python project.py
```

On startup, you can choose to start a **New Game** or **Load** a previously saved game.

---

## Gameplay

### Jobs

| Job             | Wage (coins)| IQ Required |
|-----------------|:-----------:|:-----------:|
| Delivery Worker | 2           | 0           |
| Accountant      | 6           | 5           |
| Lawyer          | 10          | 10          |
| Politician      | 15          | 18          |

Only jobs you qualify for (based on current IQ) will be displayed.

### Food

| Food        | Cost (coins) | IQ Bonus |
|-------------|:------------:|:--------:|
| Hot Dog     | 3            | +2       |
| Hamburger   | 6            | +5       |
| Cheese Cake | 12           | +10      |

### Playing

Selecting **Play** costs nothing and grants +1 IQ. A great way to get started with no money!

---

## Save System

Game data is stored in `save.csv` in the project directory. The file stores your PiXiu's name, IQ, and money. To save, select option `5` from the main menu. To load a previous save, select `2` at startup.

---

## Project Structure

```
project/
├── project.py       # Main game file
├── test_project.py  # Pytest unit tests
├── requirements.txt # Dependencies of the project
├── save.csv         # Auto-generated save file (after first save)
└── README.md        # This file
```

---

## Running Tests

Unit tests are written with [pytest](https://docs.pytest.org/). To run them:

```bash
pytest test_project.py
```

Tests cover:
- `can_afford()` — checks if the player has enough money
- `can_do()` — checks if the player's IQ meets job requirements
- `save_game()` / `load_game()` — verifies save and load integrity

---

## Known Limitations

- Audio output requires compatible hardware and drivers. Cloud or containerized environments will silently skip TTS.
- Only one save slot is supported (one `save.csv` file).
- The game is entirely text-based; no GUI is included in this version.

---

## Author

LIU, Xinran

Created as a Final Project for [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/).
