# PulseAim

A minimalist 2D aim trainer made with Python and Pygame. Everything is drawn with simple geometric shapes: no sprites, no images, no external assets.

## About

PulseAim started as a way to practice programming and ended up as a small aim trainer with several modes, statistics, procedural audio, and a hidden easter egg.

## Modes

**Classic (click)**
- **EASY**: large circle, no shrinking, 35 seconds.
- **NORMAL**: medium circle, shrinks on each hit, 30 seconds.
- **HARD**: small circle, shrinks faster, 25 seconds.
- **EXTREME**: very small circle, shrinks fast, 20 seconds, and subtracts points on miss.

**Special**
- **TRACKING**: the target moves and bounces around the screen. Keep the mouse on it to earn points. Speed increases over time and there is no time limit: press SPACE to exit.
- **PRECISION**: 50 clicks with no time limit. The target shrinks every 3 hits.

## Features

- 6 game modes
- Streak system with multiplier (x2 to x5) and a pulsing colored border
- Accuracy (%) and average reaction time (ms) at the end of each run
- Local high scores saved in JSON
- Procedural sounds generated with `math.sin` (no external audio assets, except for the easter egg music)
- Hover effects on buttons, animated title, and subtle background grid
- A hidden easter egg if you dare to press what should not be pressed...

## Controls

- **Left click**: aim and shoot in the classic modes and PRECISION
- **Hover the target**: TRACKING mode
- **SPACE**: exit a run or return to the menu

## How to run

```bash
pip install pygame
python pulseaim.py
