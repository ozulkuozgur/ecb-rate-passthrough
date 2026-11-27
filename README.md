# ECB Rate Pass-Through

How quickly and how fully do German banks pass ECB policy rate changes on to household deposit rates?

**Status:** work in progress

## Data

- ECB Deposit Facility Rate (DFR), daily since 1999, from the [ECB Data Portal](https://data.ecb.europa.eu/)
- German household deposit rates (overnight and up to 1 year, new business), monthly since 2000, from the ECB MFI Interest Rate Statistics (MIR)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/fetch_data.py
python src/build_dataset.py
python src/analyze.py
```