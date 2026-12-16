"""Create synthetic subscription histories and calculate cohort retention."""
import numpy as np
import pandas as pd


def make_subscriptions(seed: int = 67, accounts: int = 500) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    signup = rng.integers(0, 8, accounts)
    plan = rng.choice([19.0, 49.0, 99.0], accounts, p=[0.55, 0.32, 0.13])
    rows = []
    for account_id, (cohort, monthly_price) in enumerate(zip(signup, plan)):
        active = True
        for month in range(int(cohort), 12):
            if month > cohort and active:
                active = bool(rng.random() > (0.055 + 0.01 * (monthly_price == 19)))
            if active:
                rows.append({"account_id": account_id, "cohort_month": int(cohort),
                             "calendar_month": month, "age_month": month - int(cohort),
                             "monthly_revenue": float(monthly_price)})
    return pd.DataFrame(rows)


def retention_table(events: pd.DataFrame) -> pd.DataFrame:
    cohort_sizes = events.loc[events.age_month == 0].groupby("cohort_month").account_id.nunique()
    active = events.groupby(["cohort_month", "age_month"]).account_id.nunique()
    rates = active.div(cohort_sizes, level="cohort_month").rename("retention")
    return rates.unstack("age_month").sort_index()


def main() -> None:
    events = make_subscriptions()
    table = retention_table(events)
    print(f"Synthetic accounts: {events.account_id.nunique()} | active-month rows: {len(events)}")
    print("\nRetention by signup cohort (fraction of starting accounts):")
    print(table.to_string(float_format=lambda value: f"{value:.0%}"))
    mrr = events.groupby("calendar_month").monthly_revenue.sum()
    print("\nMonthly recurring revenue (synthetic currency units):")
    print(mrr.to_string(float_format=lambda value: f"{value:,.0f}"))
    print("\nCohorts are illustrative; this dataset is generated at runtime.")


if __name__ == "__main__":
    main()
