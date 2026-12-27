# MathLab GUI

A desktop app for Windows with ten tools: a calculator, quadratic, cubic and quartic equations, digital storage, a clock, a timer, a stopwatch, a notepad and a student form.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/cubic-light.webp">
  <img src="docs/cubic-dark.webp" alt="A cubic equation in MathLab GUI, with its curve, the three roots on it and the steps of the solution">
</picture>

**[Download it for Windows](https://github.com/arubbinali/mathlab-gui/releases/latest/download/MathLab-GUI.exe)**, [try it in your browser](https://doaor.com/demos/mathlab-gui/), or [see it on doaor.com](https://doaor.com/works/projects.html#mathlab).

This is the version of December 2026, built again from the beginning. The first version is still here, in [`november-2023`](november-2023). It was my first GUI project, made in Grade 11, and it placed second at our school's science and art exhibition in November 2023.

## What's inside

| Section | Tools |
| --- | --- |
| Math | Calculator for whole expressions, and digital storage in steps of 1000 or 1024 |
| Polynomials | Quadratic, cubic and quartic equations, with the curve, the real and complex roots, and the steps |
| Time | Clock, timer with alarm, and stopwatch. They go on while another tool is open |
| Other | Notepad that saves while you type, and a student form that exports to Excel |

<kbd>Ctrl</kbd> <kbd>K</kbd> jumps to any of them, and <kbd>Esc</kbd> leads back to all tools.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/home-light.webp">
  <img src="docs/home-dark.webp" alt="The home of MathLab GUI: the names of all tools beside a curve made of dust">
</picture>

## Start it

Download [`MathLab-GUI.exe`](https://github.com/arubbinali/mathlab-gui/releases/latest/download/MathLab-GUI.exe) and open it. Nothing has to be installed. It needs Windows 11, or Windows 10 with Microsoft's [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/).

The file is not signed, so Windows may ask before it opens it for the first time: **More info**, then **Run anyway**.

To start it from the source you need Windows and Python 3.12 or newer, and nothing else:

```powershell
git clone https://github.com/arubbinali/mathlab-gui.git
cd mathlab-gui
python mathlab-gui/app.py
```

Notes, entries and settings are kept in `%LOCALAPPDATA%\Arub bin Ali\MathLab GUI`.

## Project structure

```text
mathlab-gui/
├── mathlab-gui/         The app
│   ├── app.py           Start here
│   ├── mathlab/         The calculations, in Python
│   ├── ui/              The pages, in JavaScript and CSS
│   └── tests/
├── shared/              The window, the look and the dust
└── november-2023/       The first version
```

`shared` is the same in [Query Visualizer](https://github.com/arubbinali/query-visualizer) and the [Islamic Inheritance Calculator](https://github.com/arubbinali/islamic-inheritance-calculator).

## Tests

```powershell
python -m pip install pytest
python -m pytest mathlab-gui shared
node --test mathlab-gui/tests/watch.test.mjs
```

## Make the .exe

```powershell
python -m pip install pyinstaller
python shared/build.py mathlab-gui
```

## Credits

The first version was built by [Arub bin Ali](https://github.com/arubbinali), Shariq and Ahmad. The letters are [Montserrat](https://github.com/JulietaUla/Montserrat), under the SIL Open Font License.
