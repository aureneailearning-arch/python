# AureneAI Python Learning Notebooks

This repository contains two beginner-friendly Jupyter notebooks for learning Python and applying the concepts in small real-world projects.

## Prerequisites

- Python 3.10 or later
- Visual Studio Code
- The VS Code **Python** extension
- The VS Code **Jupyter** extension

The notebooks use Python's standard library only. No third-party Python packages are required.

## Installation

1. Install Python from [python.org](https://www.python.org/downloads/) and make sure **Add python.exe to PATH** is selected during Windows installation.
2. Open Visual Studio Code.
3. Install the **Python** and **Jupyter** extensions from the Extensions view.
4. Clone or download this repository:

   ```powershell
   git clone <repository-url>
   cd python
   code .
   ```

5. In VS Code, open a notebook and select a Python 3.10+ interpreter as its kernel:
   - Press `Ctrl+Shift+P`.
   - Search for **Notebook: Select Notebook Kernel**.
   - Choose the installed Python interpreter.

To verify Python before opening the notebooks:

```powershell
python --version
python -m pip --version
```

## Opening and Running the Notebooks

Open either `.ipynb` file in VS Code, then use the following controls:

- Select **Run All** from the notebook toolbar to run every cell.
- Select the play button on an individual cell to run it.
- Use `Shift+Enter` to run the current cell and move to the next cell.
- Restart the kernel if you need to clear variables and run the notebook again from the beginning.

For an interactive Jupyter browser interface instead of VS Code, install Jupyter and start the server:

```powershell
python -m pip install jupyter
python -m jupyter notebook
```

Then open the notebook URL printed in the terminal.

## What Each File Contains

### `Python_Exercises.ipynb`

A complete exercise workbook with runnable examples, solved practice tasks, and **Try it yourself** challenges.

The notebook covers:

- Printing and arithmetic operators
- Variables and data types
- Strings and string formatting
- Lists, tuples, sets, and dictionaries
- Conditionals and pattern matching
- `for` and `while` loops
- Functions and variable scope
- Classes and object-oriented programming
- Exception handling
- Text, CSV, and JSON file handling
- Decorators
- Python modules and standard-library tools
- A final student report-card challenge

Some cells contain deliberately empty challenge areas for you to complete. Saved example outputs demonstrate the expected behavior.

### `Python_Demo_Projects.ipynb`

A hands-on project workshop in which you write the implementation code yourself. The notebook provides problem statements, input data, tasks, hints, and approximate expected output.

It includes three projects:

1. **Personal Expense Tracker** - stores expenses in CSV, reads a JSON budget, totals spending, and compares budget against actual spending.
2. **Mini Banking System** - builds account classes, validates transactions, logs activity, and saves account data using JSON and exceptions.
3. **Student Result Analyser** - reads student scores from CSV, calculates grades and rankings, identifies subject results, and writes a formatted result sheet.

Follow the file setup instructions inside this notebook. Project 1 requires `budget.json`, Project 2 generates account and transaction files through your code, and Project 3 requires `students_input.csv` before its final output can be generated.
