# ECB Rate Pass-Through to German Deposit Rates

How quickly and how fully do German banks pass ECB policy rate changes on to household deposit rates?

## Key findings

- **Term deposits:** banks passed on about three quarters of ECB rate changes, in both the hiking cycle (beta 0.72) and the cutting cycle (0.75).
- **Overnight deposits:** banks passed on only about a tenth (0.13 in the hiking cycle, 0.08 in the cutting cycle).
- **Timing:** term deposit rates moved in the same month as the ECB, partly even before it. Overnight rates followed about three months later.
- **Robustness:** two checks change the betas of the completed cycles by at most 0.04.

![Deposit betas](figures/deposit_betas.png)

## Why it matters

When the ECB raises its rates, saving should become more attractive. This is one way monetary policy reaches households, but only if banks pass the higher rates on. On EUR 10,000 in an overnight account, full pass-through of the 2022-23 hikes (4.5 percentage points) would have meant about EUR 450 more interest per year. With a beta of 0.13, savers received about EUR 60.

## Data

All series come from the [ECB Data Portal](https://data.ecb.europa.eu/).

| Series | ECB key | Frequency |
|---|---|---|
| ECB deposit facility rate (DFR) | [FM.D.U2.EUR.4F.KR.DFR.LEV](https://data.ecb.europa.eu/data/datasets/FM/FM.D.U2.EUR.4F.KR.DFR.LEV) | daily, since 1999 |
| German households, overnight deposits | [MIR.M.DE.B.L21.A.R.A.2250.EUR.N](https://data.ecb.europa.eu/data/datasets/MIR/MIR.M.DE.B.L21.A.R.A.2250.EUR.N) | monthly, since 2000 |
| German households, deposits up to 1 year | [MIR.M.DE.B.L22.F.R.A.2250.EUR.N](https://data.ecb.europa.eu/data/datasets/MIR/MIR.M.DE.B.L22.F.R.A.2250.EUR.N) | monthly, since 2000 |

The bank rates are new business rates from the ECB's MFI interest rate statistics (MIR).

## Method

**Policy rate.** Since 2008 the ECB has supplied far more central bank money than banks need, so money market rates sit at the deposit facility rate. An extra euro of deposits is therefore worth the DFR to a bank, and the ECB confirmed in 2024 that it steers policy through the DFR. Before 2008 banks priced off the main refinancing rate: in January 2000, term deposits paid 3.17% while the DFR was 2.00%.

**Study period.** January 2022 to September 2026. In July 2022 the ECB raised rates for the first time in eleven years, and the first half of 2022 shows the starting level. The end date is fixed so that the results do not change when new data arrive.

**Monthly data.** The daily DFR is averaged over each month, because the bank rates are averages over all new contracts in a month.

**Deposit beta.** For each cycle:

```
beta = change in bank rate / change in DFR
```

A beta of 1 means full pass-through, a beta of 0 means none.

**Cycle windows.** The cycles are found from the DFR by fixed rules, not chosen by hand. A cycle starts in the last month before the DFR moves and ends in the first month it reaches its peak or low. All rates are measured over the same window.

**Timing.** The monthly changes of each bank rate are correlated with the DFR changes shifted by -3 to +6 months. The shift with the highest correlation is the typical reaction time.

## Results

| Cycle | Window | Overnight beta | Term beta |
|---|---|---|---|
| Hiking | 2022-06 to 2023-10 | 0.13 | 0.72 |
| Cutting | 2024-05 to 2025-07 | 0.08 | 0.75 |
| New hiking (unfinished) | 2026-05 to 2026-09 | 0.11 | 1.04 |

The 2026 cycle is not finished and the DFR has moved only 0.375 percentage points, so its beta is not comparable to the completed cycles.

Term deposit rates correlate most strongly with the DFR in the same month (0.89) and almost as strongly with the DFR one or two months later (0.82), which suggests that banks anticipate ECB decisions. Overnight rates correlate most strongly with the DFR four months earlier (0.70).

![Rates since 2022](figures/rates_since_2022.png)

## Robustness checks

- **Peak beta.** Overnight rates react with a lag, so measuring them when the DFR peaks could understate pass-through. Measured at each rate's own peak, the hiking betas change from 0.13 to 0.14 (overnight, peak in January 2024) and from 0.72 to 0.73 (term, peak in November 2023).
- **End-of-month DFR.** The monthly average splits a mid-month ECB decision over two months. With the DFR on the last day of each month, the cycles end one month earlier. Overnight betas barely change (0.13 and 0.07), term betas fall slightly (0.68 and 0.72). The unfinished 2026 cycle is very sensitive: its term beta drops from 1.04 to 0.78.

## Limitations

- Overnight deposits include current accounts (Girokonto), many of which pay 0%, so the average is below advertised Tagesgeld offers and the beta is diluted.
- For overnight deposits the ECB measures new business as the rate on all existing balances, so this series shows the stock, not new offers.
- The latest months are provisional and may be revised.
- The 2026 cycle is unfinished, and its beta depends on how the DFR is measured.
- The analysis covers Germany only.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/fetch_data.py
python src/build_dataset.py
python src/analyze.py
```

The data is downloaded from the ECB and is not stored in this repository.

## Project structure

```
ecb-rate-passthrough/
├── src/
│   ├── fetch_data.py       download the raw series from the ECB
│   ├── build_dataset.py    build one monthly table
│   └── analyze.py          betas, lags, robustness checks and charts
├── figures/                charts used in this README
├── docs/notes.md           research notes
└── requirements.txt        package versions
```
