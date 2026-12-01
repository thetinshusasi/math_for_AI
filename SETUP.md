# Setup Guide

## Prerequisites

You need to have Python 3.9+ installed on your system. Check your Python version:

```bash
python --version
```

## Step 1: Install Poetry

Poetry is a modern Python dependency manager. Install it from: https://python-poetry.org/

**On macOS/Linux:**
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

**On Windows:**
```bash
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -
```

Verify installation:
```bash
poetry --version
```

## Step 2: Install Project Dependencies

Navigate to the project directory and run:

```bash
cd /Users/tinshuadmin2/Desktop/Tech/personal/math_for_AI
poetry install
```

This will:
- Create a virtual environment
- Install all dependencies from `pyproject.toml`
- Create a `poetry.lock` file (tracks exact versions)

## Step 3: Activate the Virtual Environment

```bash
poetry shell
```

You should see the environment name in your terminal prompt.

## Step 4: Start Jupyter Lab

```bash
jupyter lab
```

This will open Jupyter Lab in your browser. Navigate to the `notebooks/` folder and open `01_getting_started.ipynb` to get started!

## Common Commands

### Add a new dependency
```bash
poetry add numpy  # automatically updates pyproject.toml and poetry.lock
```

### Add a development dependency
```bash
poetry add --group dev black  # for formatting tools, test runners, etc.
```

### Remove a dependency
```bash
poetry remove numpy
```

### Update all dependencies
```bash
poetry update
```

### Run tests
```bash
pytest
```

### Format code
```bash
black src/ tests/
```

### Lint code
```bash
flake8 src/ tests/
```

### Exit the virtual environment
```bash
exit  # or just close the terminal
```

## Troubleshooting

### "Command not found: poetry"
Make sure Poetry is in your PATH. After installing, restart your terminal.

### Virtual environment issues
If you have problems, deactivate and reinstall:
```bash
poetry env remove python3.11
poetry install
```

### Jupyter not launching
Make sure you're in the Poetry shell:
```bash
poetry shell
jupyter lab
```

### Import errors in notebooks
Make sure your notebook is in the correct location and the path is set correctly. The `01_getting_started.ipynb` already has this configured.
