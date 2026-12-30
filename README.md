# Subscription Cohort Insights

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Cohort%20Analysis-150458)
![NumPy](https://img.shields.io/badge/NumPy-Simulation-013243)

A synthetic subscription analytics project that calculates cohort retention and monthly recurring revenue.

## What this project demonstrates

- Synthetic account-history generation
- Signup cohort assignment
- Cohort age calculation
- Retention pivot-table analysis
- Monthly recurring revenue aggregation
- Reproducible seeded examples

## Cohort pipeline

```text
Synthetic account histories
        |
        +-- Signup month
        +-- Plan price
        `-- Monthly active status
                |
                v
Retention matrix + MRR totals
```

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Project structure

```text
subscription-cohort-insights/
|-- main.py
|-- requirements.txt
`-- README.md
```

## Limitations

The account histories and churn patterns are simulated. Metrics do not represent a real subscription business and should not be used for forecasting or investment decisions.
