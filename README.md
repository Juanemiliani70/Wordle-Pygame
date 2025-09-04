# Wordle-Pygame

A Pygame implementation of the popular Wordle game. Guess the hidden word in 6 tries!

## Features
- Classic Wordle gameplay
- Color-coded hints (green for correct, yellow for correct letter wrong position, gray for wrong)
- Keyboard input support
- Custom background image

## How to Play
1. Type a letter using your keyboard.
2. Press Enter to submit a guess.
3. The color of the tiles will change to show how close your guess was:
   - Green: correct letter and position
   - Yellow: correct letter, wrong position
   - Gray: wrong letter
4. You have 6 attempts to guess the word correctly.

## Screenshots

![Screenshot 1](img_juego/imagen1.jpg)
![Screenshot 2](img_juego/imagen2.jpg)


## Requirements
- Python 3.x
- Pygame library

## Installation
```bash
git clone https://github.com/yourusername/Wordle-Pygame.git
cd Wordle-Pygame
pip install pygame
python juego.py
