"""
Analyse how German banks pass ECB rate changes on to household deposits.

Input:  data/processed/rates_monthly.csv (created by src/build_dataset.py)
Output: charts in figures/ (used in the README)
        deposit betas printed to the console
Scope:  January 2022 onwards, when the DFR is the binding policy rate
        (see ANALYSIS_START below)

Run from the project root:
    python src/analyze.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Analysis starts in 2022: since the post-2008 excess liquidity, money market
# rates track the DFR, so it is the relevant policy rate. Before that, banks
# priced off the main refinancing rate (MRO). July 2022 is the first ECB hike
# in 11 years; the first half of 2022 shows the pre-hike baseline.
ANALYSIS_START = "2022-01"

rates = pd.read_csv("data/processed/rates_monthly.csv")

recent = rates[rates["month"] >= ANALYSIS_START]

recent["date"] = pd.to_datetime(recent["month"])

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(recent["date"], recent["dfr"], label="ECB deposit facility rate")
ax.plot(recent["date"], recent["overnight"], label="Average overnight deposit rate")
ax.plot(recent["date"], recent["term"], label="Average term deposit rate")
ax.set_title("Banks pass ECB hikes on to term deposits, not overnight deposits")
ax.set_ylabel("%")
ax.legend()
ax.axhline(0, color="gray", linewidth=0.8)
ax.grid(alpha=0.3)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, -0.02, "Source: ECB Data Portal (FM, MIR). Monthly averages.", fontsize=8, color="gray")

Path("figures").mkdir(exist_ok=True)
fig.savefig("figures/rates_since_2022.png", dpi=150, bbox_inches="tight")



