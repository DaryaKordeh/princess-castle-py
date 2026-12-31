# Princess Magic Castle

![Dashboard](images/princesscastle.png)
<img src="images/princesscastle.png" width="500">

A small animated fairy-tale scene written in Python with Tkinter.
I made it to practice classes, the Canvas widget and simple animation.It's for my little sister (:      

## Features
- 🏰 Pink castle with waving flags
- 🌸 Falling flower petals and twinkling stars
- 👸 A princess you can move around
- ✨ Magic sparkles that follow your mouse
- 🎆 Heart-and-star fireworks
- 🌙 Day and night themes

## How to run
Python 3.8+ is enough, no `pip install` needed.

```bash
python main.py
```

On some Linux systems you need Tkinter first: `sudo apt install python3-tk`

## Controls
| Key          | Action 

| ← →           | Walk |
| Space         | Fireworks |
| N             | Day / night |
| Mouse click   | Magic burst |

## Project structure
```
main.py       # window, keyboard/mouse events, animation loop
scene.py      # sky, moon/sun and castle
princess.py   # the princess character
effects.py    # stars, petals and sparkles
settings.py   # size and colors
```

## Ideas for later
- Collect falling gems and keep a score
- Add background music


DARYA KORDEH
