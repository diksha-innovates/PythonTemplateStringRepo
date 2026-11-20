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
# From the root of this repo (the folder containing this README)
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
   - `.venv314` (or Python 3.14) for every other script in this repo (all t-string demos)
4. Optional: create tasks or launch configurations per interpreter.

## How to Run
From the repo root:

```bash
# Python 3.12 demo
python3.12 fstring_demo.py

# Python 3.14 demos (all require t-strings / PEP 750)
python3.14 tstring_demo.py
python3.14 template_structure_demo.py
python3.14 safe_sql_demo.py
python3.14 html_escape_demo.py
python3.14 i18n_demo.py
```

If you created the virtual environments above, activate the matching one
first (`source .venv312/bin/activate` or `source .venv314/bin/activate`)
and run the scripts with `python` instead of `python3.12` / `python3.14`.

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

### `safe_sql_demo.py`
Shows why t-strings are useful beyond simple printing: the literal SQL text
and the user-supplied values stay separate, so you can build a safely
parameterized query instead of pasting untrusted input into the SQL string
(which is what an f-string would do, opening the door to SQL injection).

```
UNSAFE EQUIVALENT (what an f-string would eagerly produce):
SELECT * FROM users WHERE name = Asha'; DROP TABLE users; -- AND age >= 21
^ Notice the attacker's SQL fragment lands directly in the query text.

SAFE T-STRING RESULT:
Query : SELECT * FROM users WHERE name = ? AND age >= ?
Params: ("Asha'; DROP TABLE users; --", 21)

STRUCTURE NOTE:
The malicious value never touches the SQL text; it travels as a bind
parameter, exactly how sqlite3/psycopg2/etc. expect untrusted input.
```

### `html_escape_demo.py`
Shows the same safety pattern applied to HTML rendering: trusted literal
markup is emitted as-is, while interpolated values are escaped with
`html.escape()` before being inserted, preventing cross-site scripting (XSS).

```
UNSAFE EQUIVALENT (what an f-string would eagerly produce):
<p>Welcome, Asha!</p><p>Comment: <script>alert('xss')</script></p>
^ The <script> tag would execute if sent to a browser as-is.

SAFE T-STRING RESULT (values escaped, markup untouched):
<p>Welcome, Asha!</p><p>Comment: &lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;</p>

STRUCTURE NOTE:
template.strings (trusted markup) is emitted verbatim; only
template.values (untrusted data) is passed through html.escape().
```

### `i18n_demo.py`
Shows how keeping literal text separate from values lets you translate a
message into multiple languages while reusing the same runtime values,
without rewriting the original interpolation per language.

```
TEMPLATE (language-independent structure):
Literal segments: ('Hello, ', '! You have ', ' new messages.')
Values          : ('Asha', 3)

[en] Hello, Asha! You have 3 new messages.
[fr] Bonjour, Asha ! Vous avez 3 nouveaux messages.
[hi] Namaste, Asha! Aapke paas 3 naye sandesh hain.

STRUCTURE NOTE:
Because the literal text and the values are kept separate, the same
Template object can be rendered in any language without re-running
the original f-string/format call for each locale.
```

## Learning Goals
After running the demos, you will understand:

- The difference between plain strings, `str.format()`, and f-strings.
- That f-strings evaluate expressions immediately into a `str`.
- That t-strings preserve structure and return a Template object.
- How `template.strings` and `template.values` expose the template structure for safe processing.
- How that structure prevents injection bugs when building SQL (`safe_sql_demo.py`).
- How that structure prevents XSS when rendering HTML (`html_escape_demo.py`).
- How that structure enables translating a message into multiple languages (`i18n_demo.py`).
