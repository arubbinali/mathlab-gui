# MathLab GUI

Ten tools on one page. Point at a name and the dust shows what is behind it; click, and the name becomes the heading of the tool.

- Calculator: whole expressions with brackets, functions and powers, exact fractions, a history, and errors marked where they are
- Quadratic, cubic and quartic: typeset, with numbers to drag, the curve, the roots on it, the complex plane, and the steps to the solution
- Digital storage: every unit at once, in steps of 1,000 like the first version, or of 1,024 with the right names
- Clock, timer and stopwatch, large enough to leave on the screen. They run on while another tool is open
- Notepad: several notes that save themselves, text files in and out
- Student form: checked entries that become an Excel file
- Documentation and credits

The first version was made in grade 11 by Shariq, Arub and Ahmed.

## Start it

`MathLab GUI.exe`, or from here:

```powershell
python app.py
```

It needs Python (made with 3.14) and nothing else. The window is the WebView2 that belongs to Windows 11. Notes, entries and settings are kept in `%LOCALAPPDATA%\Arub bin Ali\MathLab GUI`.

| Key | |
|---|---|
| Ctrl K | jump to a tool |
| Escape | back to all tools |
| F11 | full screen |
| Space, L, R | start and stop, lap, reset |
| Ctrl N, O, S | new note, open one, save it as a file |

## Where things are

| | |
|---|---|
| `mathlab/calculate.py` | reads and works out an expression, without `eval` |
| `mathlab/equations.py` | the roots, and the steps that lead to them |
| `mathlab/storage.py` | bits, bytes and the units above them |
| `mathlab/timer.py` | the timer, by the clock of the computer |
| `mathlab/notes.py` | the notes, and reading text files |
| `mathlab/students.py` | what a right entry looks like |
| `mathlab/spreadsheet.py` | writes the Excel file |
| `ui/` | the pages. `forms.js` is where the dust learns its figures |

## Tests

```powershell
python -m pytest tests
node --test tests/watch.test.mjs
```
