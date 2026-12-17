# 🐍 Snake Game

A classic Snake game built with Python and tkinter, made for learning purposes.

![Gameplay screenshot](snake-game-screenshot.png)

## Features

- Snake controlled with the arrow keys
- Snake body grows when it eats food

## Controls

| Key | Action |
|-----|--------|
| ↑ ↓ ← → | Move the snake |

### Requirements

- Python 3.x
- tkinter (included with Python on Windows and macOS; on Ubuntu/Debian install it with `sudo apt install python3-tk`)

### Run it

```bash
git clone https://github.com/Berk4patiev/snake-game.git
cd snake-game
python snake.py
```
On Windows, if python isn't recognized, use py snake.py instead. On macOS and Linux, you may need python3 snake.py.

## What I Learned

- Building a GUI with tkinter
- Handling keyboard input with event binding
- Tracking the snake's body as an ordered collection of positions
- Problem solving and breaking a game down into smaller parts

## Known Issues

- The game has no natural ending.
- The snake is not supposed to reverse into itself, but if the arrow keys are pressed fast enough, it can still turn in the opposite direction.

## Future Improvements

- Add a natural game ending
- High score saving
- Let the snake come out on the opposite side when it leaves the screen

## AI Assistance

I used Claude (an AI assistant by Anthropic) as a learning aid while building this project. I did not ask it to write the game for me. Instead, I used it to:

- Ask how the code in the tutorial video works
- Understand errors I ran into
- Brainstorm ideas, such as how to make the snake's body follow its head, where I asked for hints and worked out the solution myself

I wrote the code myself and used AI to help me understand errors and concepts.

## Credits

Inspired by [Kenny Yip Coding](https://www.youtube.com/@KennyYipCoding)'s tutorial: [Code Snake Gmae in Python](https://youtu.be/FtqWCo1_I4g).
Based on the tutorial, I changed the background and the snake's colors, and I wrote my own logic for how the snake's body follows its head.
