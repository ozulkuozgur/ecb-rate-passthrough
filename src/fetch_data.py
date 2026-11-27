"""
Fetch the ECB policy rate and German household deposit rates as raw data.

Source: ECB Data Portal API (series keys are listed in SERIES below)
    dfr        ECB deposit facility rate, daily, euro area, since 1999
    overnight  German households, overnight deposits, monthly
    term       German households, deposits up to 1 year, monthly
Output: data/raw/<name>.csv for each series (columns: TIME_PERIOD, OBS_VALUE)

Run from the project root:
    python src/fetch_data.py
"""

from pathlib import Path

import pandas as pd

BASE_URL = "https://data-api.ecb.europa.eu/service/data/"

# ECB Data Portal series keys.
# Look up any series at: https://data.ecb.europa.eu/data/datasets/<DATASET>/<DATASET>.<KEY>

SERIES = {
    "dfr": "FM/D.U2.EUR.4F.KR.DFR.LEV",  # ECB deposit facility rate, daily
    "overnight": "MIR/M.DE.B.L21.A.R.A.2250.EUR.N",  # DE households, overnight deposits, new business
    "term": "MIR/M.DE.B.L22.F.R.A.2250.EUR.N",  # DE households, deposits up to 1 year, new business
}


def fetch_series(series_key, output_path):
    """Download an ECB series, keep the date and value columns, save it to output_path and return it."""
    url = BASE_URL + series_key + "?format=csvdata"
    series_raw = pd.read_csv(url)
    series = series_raw[["TIME_PERIOD", "OBS_VALUE"]]
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    series.to_csv(output_path, index=False)
    return series


for name, key in SERIES.items():
    series = fetch_series(key, f"data/raw/{name}.csv")
    print(name, series.shape)