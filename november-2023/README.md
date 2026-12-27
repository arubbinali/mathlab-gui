# MathLab GUI, November 2023

This is the first version, from November 2023. [The new version](../README.md) is on the front page of this repository.

A full-screen desktop toolbox with equation solvers, a calculator, unit conversions, timers and a notepad, built with Python and Tkinter.

It was my first GUI project, made in Grade 11. It placed second at our school's science and art exhibition in November 2023.

![The MathLab calculator](docs/screenshot.jpg)

## What's inside

| Section | Tools |
| --- | --- |
| Math | Calculator, data-size conversions, and quadratic, cubic and quartic equation solvers |
| Time | Clock, timer with alarm, stopwatch |
| Other | Notepad, and a student form that saves to Excel |

## Run it

You need Windows and Python 3.10+.

```powershell
git clone https://github.com/arubbinali/mathlab-gui.git
cd mathlab-gui/november-2023
python -m pip install -r requirements.txt
python launcher.py
```

It opens full screen. Use the Exit button on the main page to close it. The student form saves to `Documents\MathLab GUI\sheet.xlsx`.

## Project structure

```text
november-2023/
├── launcher.py      Start here (also works without a sound device)
├── mathlab_gui.py   Every page and tool
├── paths.py         Finds the assets and the Excel file
└── assets/          Background and sounds
```

## Credits

Built by [Arub bin Ali](https://github.com/arubbinali), Shariq and Ahmad.
