first line

# Project overview
my-mini-sim is a small personal practice sandbox for learning Python packaging, filesystem layout and Git workflows.

## Setup and installation
uv is required.
running uv sync creates ./.venv/, installs the package and also dependencies from ./pyproject.toml and ./uv.lock.

## How to run
1. Running the package as a module: uv run python -m my_mini_sim.
2. The script command uv run my-mini-sim invokes __init__.py's main currently.

## How to run tests
Tests live in ./tests/ and will be executed by uv run pytest in the future.

last line

Fast-forward feature note.


Main branch update.
