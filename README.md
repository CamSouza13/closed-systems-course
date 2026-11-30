# Mass balance in closed ecological systems

A six-lesson module for an upper-level or graduate course in environmental data science, ecology, or life support engineering. Each lesson is an executed Jupyter notebook with worked code and three exercises.

Status: version 0.1.0. The module has not been taught or reviewed by another instructor. Worked solutions to all 18 exercises are in `solutions/solutions.ipynb`.

## Lessons

| # | Notebook | Objective |
|---|---|---|
| 1 | `01_element_accounting` | Convert compound masses to element masses and check that a reaction balances |
| 2 | `02_closure_metrics` | Compute per-element budgets and closure from a transfer ledger |
| 3 | `03_stoichiometric_simulation` | Simulate a two-compartment loop and verify element conservation |
| 4 | `04_leak_rate` | Estimate the air exchange rate of a sealed volume from tracer decay |
| 5 | `05_network_analysis` | Describe a system as a flow network and compute its cycling index |
| 6 | `06_sizing_and_aquaculture` | Size a crop area and a biofilter from steady-state balances |

Suggested pacing is one lesson per session, with Lessons 1 and 2 combined for a one-week unit.

## Data in the lessons

- Lessons 2, 3, and 4 use synthetic values, labeled as such in each notebook.
- Lesson 5 uses the oyster reef model of Dame and Patten (1981).
- Lesson 6 uses NASA baseline crew values as cited in Frontiers in Space Technologies (2024), a wheat productivity range from NASA/TM-20205008832, and the aquaculture worked example of Losordo and DeLong. Sources are named in the notebook.

## Setup

The notebooks need `closedloop`, `enaflow`, and `rasbudget`, plus `matplotlib` and `jupyter`.

```
pip install -r requirements.txt
jupyter lab notebooks/
```

The three packages install from GitHub. Those repositories are private as of 2026-11-29, so students cannot install them until they are made public.

## Checking the notebooks

```
python run_notebooks.py
```

This executes every notebook from top to bottom and fails on any error. Each notebook contains assertions on its key results.

## License

MIT.
