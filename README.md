# Reproducible Demo

A small reproducible Python project managed with [uv](https://docs.astral.sh/uv/).

This project demonstrates a reproducible environment for Assignment 11. The script downloads the Iris dataset, loads it with `pandas`, and prints a short summary.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.13+; `uv` can install/manage the required Python version if needed

## Setup

Clone the repo and sync the environment from the lockfile:

```bash
git clone https://github.com/Schiao-Lee/RR_11.git
cd RR_11
uv sync
```

## Run

```bash
uv run python main.py
```

## Dependencies

- pandas
- requests

## Reproducibility note

The `uv.lock` file is included so another user can recreate the same package environment.
