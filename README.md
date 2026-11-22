# ECB Rate Pass-Through

How quickly and how fully do German banks pass ECB policy rate changes on to household deposit rates?

**Status:** work in progress

## Data

- ECB Deposit Facility Rate (DFR), daily since 1999, from the [ECB Data Portal](https://data.ecb.europa.eu/)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/fetch_data.py
```