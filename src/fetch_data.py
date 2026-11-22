"""
Fetch the ECB Deposit Facility Rate (DFR) and save it as raw data.

Source: ECB Data Portal API, series FM.D.U2.EUR.4F.KR.DFR.LEV
        (daily, euro area, 1999 to today)
Output: data/raw/dfr.csv (columns: TIME_PERIOD, OBS_VALUE)

Run from the project root:
    python src/fetch_data.py
"""
import pandas as pd

DFR_URL = "https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV?format=csvdata"

dfr_raw = pd.read_csv(DFR_URL)

dfr = dfr_raw[["TIME_PERIOD", "OBS_VALUE"]]

dfr.to_csv("data/raw/dfr.csv", index=False)

print(dfr.head())

print(dfr.shape)