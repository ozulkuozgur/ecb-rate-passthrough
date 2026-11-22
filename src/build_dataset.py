"""
Build a monthly dataset of the ECB policy rate and German deposit rates.

Input:  data/raw/dfr.csv, data/raw/overnight.csv, data/raw/term.csv
        (created by src/fetch_data.py)
Output: data/processed/rates_monthly.csv
        (columns: month, dfr, overnight, term)

Method: the daily DFR is converted to a monthly average, because the
MIR new-business rates are averages over all contracts in the month.

Run from the project root:
    python src/build_dataset.py
"""

from pathlib import Path
import pandas as pd

dfr = pd.read_csv("data/raw/dfr.csv")

dfr["month"] = dfr["TIME_PERIOD"].str[:7] 

dfr_monthly = dfr.groupby("month")["OBS_VALUE"].mean()

dfr_monthly = dfr_monthly.reset_index(name="dfr")

overnight = pd.read_csv("data/raw/overnight.csv")
overnight = overnight.rename(columns={"TIME_PERIOD": "month", "OBS_VALUE": "overnight"})

term = pd.read_csv("data/raw/term.csv")
term = term.rename(columns={"TIME_PERIOD": "month", "OBS_VALUE": "term"})

rates = dfr_monthly.merge(overnight, on="month").merge(term, on="month")


Path("data/processed").mkdir(parents=True, exist_ok=True)
rates.to_csv("data/processed/rates_monthly.csv", index=False)
print(f"Saved {rates.shape[0]} months to data/processed/rates_monthly.csv")