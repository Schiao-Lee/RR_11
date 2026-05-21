# Reproducible Demo

A small reproducible Python project managed with [uv](https://docs.astral.sh/uv/).

## Requirements
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.12+ (uv will install if missing)

## Setup
Clone the repo and sync the environment from the lockfile:

​```bash
git clone <your-repo-url>
cd reproducible-demo
uv sync
​```

## Run
​```bash
uv run main.py
​```

## Dependencies
- pandas
- requests
