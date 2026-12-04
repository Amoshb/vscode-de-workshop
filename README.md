# VS Code and AI-assisted coding: workshop repository

Starter files for the Mon 7 Dec workshop. You'll fork this repository, clone your fork into your `df-data-engineering` folder, and work in it all morning.

## What's in here

| Folder or file | Used in | What it is |
|---|---|---|
| `notebooks/late_returns.ipynb` | Notebooks to scripts | A notebook you'll run in VS Code, then turn into a script |
| `pipeline/late_fees.py` | Debugger, exercise | A script with two bugs to find with the debugger |
| `data/rentals_2022_08.csv` | Debugger, exercise | August 2022 rentals from Pagila, so `late_fees.py` runs without a database |
| `extensions/df-pagila-snippets-0.1.0.vsix` | Extensions, exercise | A small company extension to install by hand |
| `extensions/df-pagila-snippets/` | Extensions | The source of that extension: a manifest and two snippet files |
| `copilot/` | AI-assisted coding | The Copilot challenge: three tasks, with tests |
| `.env.example` | Notebooks to scripts | Copy it to `.env` and fill in your Pagila login |
| `requirements.txt` | Set-up | The Python packages the workshop needs |

## Set up

1. Copy `.env.example` to `.env` and fill in your own details, the same ones you use in DBeaver. `.env` is listed in `.gitignore`, so Git never commits it.
2. Check the packages are in your conda environment. In the VS Code terminal:

       pip install -r requirements.txt

## Run things

Always run commands from this repository folder (the top level, where this README is).

    python pipeline/late_fees.py
    pytest copilot
