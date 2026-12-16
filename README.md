# Subscription Cohort Insights

A cohort analysis that turns generated subscription histories into monthly retention and recurring-revenue tables.

**Stack:** Python ? pandas ? cohort analysis ? SaaS metrics

## Features

- Simulates signup month, plan price and account activity.
- Measures retention by cohort age.
- Summarizes recurring revenue by calendar month.
- Uses a fixed seed so the example is repeatable.

## Method

An account is counted active in a month when its generated subscription remains active. Cohort retention divides active accounts by accounts in that cohort's first month.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Data

Account histories and prices are simulated locally when the script runs.

## Limitations

The retention pattern is deliberately synthetic and should not be used to forecast a real subscription business.

## Repository layout

```text
.
??? main.py
??? requirements.txt
??? LICENSE
??? README.md
```
