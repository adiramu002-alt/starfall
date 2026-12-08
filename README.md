# 🚀 Starfall

**Video Demonstration:** (https://youtu.be/9SG4--oxzoA)>
**GitHub Repository:** (https://github.com/adiramu002-alt/starfall.git)

## About

Starfall is a top-down arcade space shooter built in Python with Pygame. The
player pilots a ship, dodges and destroys waves of falling enemies, and
survives as long as possible while the difficulty ramps up. It was built as the
final project for Programming for Digital Artists, applying skills from the
course — classes, game loops, collision detection, particle systems, and
real-time animation — in a project larger in scope than the labs.

The game opens on a title screen, runs through active gameplay with a score and
lives system, and ends on a game-over screen that can be restarted. Enemies
spawn faster as the score climbs, destroyed enemies burst into particle
explosions, and taking damage flashes the screen red for feedback.

## How to Play

- **Move:** Arrow keys or WASD
- **Shoot:** Spacebar
- **Start:** Press SPACE on the title screen
- **Restart:** Press R after game over

Each enemy destroyed is worth 10 points. Colliding with an enemy costs a life;
lose all three and it's game over.

## Features

- Player ship with smooth movement, clamped to the screen edges
- Shooting with a fire-rate cooldown
- Enemies spawning at random positions and speeds
- Rect-based collision detection (bullets vs. enemies, player vs. enemies)
- Particle explosion effects on enemy destruction
- Score and lives HUD
- Start, play, and game-over/restart game states
- Difficulty scaling — faster spawns as the score increases
- Red screen-flash damage feedback

## Files

- `src/project.py` — the full game
- `requirements.txt` — third-party libraries (pygame-ce)
- `proposal.md` — the original project proposal
- `README.md` — this file

## Requirements & How to Run

```bash
python -m pip install -r requirements.txt
python src/project.py
```

## Future Improvements

- Multiple enemy types with different behaviors
- Power-ups (rapid fire, shields, extra lives)
- Sound effects and background music
- Sprite art in place of the placeholder shapes
- A persistent high-score system
