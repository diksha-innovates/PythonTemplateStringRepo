# pep750-template-strings-demo

## Introduction
Python string formatting has evolved over time:

- **Normal strings** are plain text; no interpolation happens automatically.
- **PEP 498 (f-strings)** introduced inline expression interpolation that evaluates immediately to `str`.
- **PEP 750 (template strings / t-strings)** introduce a `t"..."` syntax that preserves structure as a Template object instead of eagerly producing a string.

This repository provides small, focused demos to help you see the differences.

## Requirements
- Python 3.12+ for the f-string demo
- Python 3.14+ for t-strings (PEP 750)
- No external dependencies
Tested locally with:
- Python 3.12.4
- Python 3.14.3

## Install Python 3.12 and 3.14 (macOS with Homebrew)
Install both versions:

```bash
brew install python@3.12 python@3.14
```

Verify versions:

```bash
python3.12 --version
python3.14 --version
```

## Create Environments (Optional, Recommended)
Create two virtual environments in the repo:

```bash
cd /Users/manishtiwari/Desktop/VSC/PythonTStringsDemo/pep750-template-strings-demo
python3.12 -m venv .venv312
python3.14 -m venv .venv314
```

Activate a venv when you want to run that version:

```bash
source .venv312/bin/activate
python --version
deactivate

source .venv314/bin/activate
python --version
deactivate
```

## Setup (VS Code)
1. Open this folder in VS Code.
2. Install the Python extension if needed.
3. Use the interpreter selector to pick:
   - `.venv312` (or Python 3.12) for `fstring_demo.py`
   - `.venv314` (or Python 3.14) for `tstring_demo.py` and `template_structure_demo.py`
4. Optional: create tasks or launch configurations per interpreter.

## How to Run
From the repo root:

```bash
python3.12 fstring_demo.py
python3.14 tstring_demo.py
python3.14 template_structure_demo.py
```

## Expected Outputs (Verified)
These outputs were captured using Python 3.12.4 and 3.14.3.

### `fstring_demo.py`
```
NORMAL STRING (no interpolation):
Hello, {name}. You bought {count} items.

FORMAT STRING (.format):
Hello, Asha. You bought 3 items.

F-STRING (evaluates expressions):
Hello, Asha. You bought 3 items.

F-STRING (expressions and formatting):
Total = 59.98

F-STRING RESULT TYPE:
<class 'str'> -> ASHA has 4 items now.
```

### `tstring_demo.py`
```
T-STRING (template object, not a str):
Template(strings=('Hello, ', '. You bought ', ' items.'), interpolations=(Interpolation('Asha', 'name', None, ''), Interpolation(3, 'count', None, '')))
Type: <class 'string.templatelib.Template'>

F-STRING (eager str):
Hello, Asha. You bought 3 items.
Type: <class 'str'>

T-STRING WITH EXPRESSION:
Template(strings=('Total = ', ''), interpolations=(Interpolation(59.985, 'count * price', None, ''),))
Type: <class 'string.templatelib.Template'>
```

### `template_structure_demo.py`
```
TEMPLATE OBJECT:
Template(strings=('Hello, ', '! Total = ', ''), interpolations=(Interpolation('Asha', 'name', None, ''), Interpolation(59.985, 'count * price', None, '')))
Type: <class 'string.templatelib.Template'>

template.strings (literal pieces):
('Hello, ', '! Total = ', '')

template.values (evaluated values):
('Asha', 59.985)

STRUCTURE NOTE:
The template keeps static text in 'strings' and dynamic parts in 'values'.
```

## Learning Goals
After running the demos, you will understand:

- The difference between plain strings, `str.format()`, and f-strings.
- That f-strings evaluate expressions immediately into a `str`.
- That t-strings preserve structure and return a Template object.
- How `template.strings` and `template.values` expose the template structure for safe processing.
