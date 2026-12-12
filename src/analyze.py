"""
Analyse how German banks pass ECB rate changes on to household deposits.

Input:  data/processed/rates_monthly.csv (created by src/build_dataset.py)

Output: figures/rates_since_2022.png and figures/deposit_betas.png;
        cycle betas and lag correlations printed to the console

Scope:  January 2022 to September 2026, when the DFR is the binding
        policy rate (see ANALYSIS_START and ANALYSIS_END below)

Notes:  overnight deposits include current accounts (Girokonto);
        the latest months are provisional and may be revised.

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

# The study covers a fixed period so that results stay the same when new
# data arrives. September 2026 is the last month with bank data at the time
# of the analysis (November 2026).
ANALYSIS_END = "2026-09"


def cycle_beta(data, column, start, end, dfr_column="dfr"):
    """Return the share of the DFR change from start to end passed on to column."""

    # Change in the bank rate between start and end
    bank_change = data.loc[end, column] - data.loc[start, column]

    # Change in the DFR over the same window
    dfr_change = data.loc[end, dfr_column] - data.loc[start, dfr_column]

    # Share of the DFR change passed on to the bank rate
    return bank_change / dfr_change


def peak_beta(data, column, start, dfr_end, search_end):
    """Return the beta measured at the bank's own peak (or trough) and its month.

    The bank rate is searched from start to search_end: the maximum if the DFR
    rose from start to dfr_end, the minimum if it fell.
    """

    dfr_change = data.loc[dfr_end, "dfr"] - data.loc[start, "dfr"]

    window = data.loc[start:search_end, column]
    if dfr_change > 0:
        peak_month = window.idxmax()
    else:
        peak_month = window.idxmin()
    bank_change = window[peak_month] - window[start]
    return bank_change / dfr_change, peak_month


def find_cycles(dfr):
    """Return the start and end months of the hiking, cutting and new hiking
    cycles found in a monthly DFR series."""

    # Hiking cycle, found from the data: it ends in the first month the DFR
    # reaches its peak and starts in the last month it was at its pre-hike low.
    hike_end = dfr.idxmax()
    before_peak = dfr.loc[:hike_end]
    lowest = before_peak.min()
    hike_start = before_peak[before_peak == lowest].index[-1]

    # Cutting cycle, found from the data: it starts in the last month the DFR is
    # at its peak and ends in the first month it reaches its post-peak low.
    # Both searches stay inside the fixed study period.
    cut_start = dfr[dfr == dfr.max()].index[-1]
    cut_end = dfr.loc[cut_start:].idxmin()

    # New hiking cycle (2026), found from the data: it starts in the last month
    # the DFR is at its post-cut low and ends with the study period, since the
    # cycle is not finished.
    after_cuts = dfr.loc[cut_end:]
    new_hike_start = after_cuts[after_cuts == after_cuts.min()].index[-1]

    return hike_start, hike_end, cut_start, cut_end, new_hike_start


rates = pd.read_csv("data/processed/rates_monthly.csv")

recent = rates[(rates["month"] >= ANALYSIS_START) & (rates["month"] <= ANALYSIS_END)]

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

by_month = recent.set_index("month")

hike_start, hike_end, cut_start, cut_end, new_hike_start = find_cycles(by_month["dfr"])

print("Cycle betas (monthly average DFR)")
print(f"Hiking cycle: {hike_start} to {hike_end}")
for column in ["overnight", "term"]:
    beta = cycle_beta(by_month, column, hike_start, hike_end)
    print(f"{column} hiking beta: {beta:.2f}")

print(f"Cutting cycle: {cut_start} to {cut_end}")
for column in ["overnight", "term"]:
    beta = cycle_beta(by_month, column, cut_start, cut_end)
    print(f"{column} cutting beta: {beta:.2f}")

# Betas are "so far": banks adjust with a lag and the DFR change is small,
# so these values are noisy and not comparable to completed cycles.
new_hike_end = ANALYSIS_END

print(f"New hiking cycle: {new_hike_start} to {new_hike_end}")
for column in ["overnight", "term"]:
    beta = cycle_beta(by_month, column, new_hike_start, new_hike_end)
    print(f"{column} new hiking beta so far: {beta:.2f}")

# Lag analysis: when do banks react? Correlate each month's change in the
# bank rate with the DFR change k months earlier (k > 0: banks lag the ECB)
# or k months later (k < 0: banks anticipate the ECB). The k with the highest
# correlation is the typical reaction time. The range -3..6 is fixed in
# advance: about two ECB meetings ahead, half a year behind. Correlation
# measures timing, not size (that is the beta). Consecutive DFR moves and
# monthly averaging spread the peak over several k, so read it as an indicator.
print("\nLag analysis (correlation of monthly changes, DFR shifted by k months)")
changes = by_month[["dfr", "term", "overnight"]].diff()
for k in range(-3, 7):
    correlation_term = changes["term"].corr(changes["dfr"].shift(k))
    correlation_overnight = changes["overnight"].corr(changes["dfr"].shift(k))
    print(f"lag {k:2d}: term {correlation_term:.2f}, overnight {correlation_overnight:.2f}")

# Peak beta (robustness check): overnight rates react with a lag (see the lag
# analysis), so measuring the bank rate at the DFR peak could understate
# pass-through. Here the bank rate is measured at its own peak (hiking) or
# trough (cutting), searched from the cycle start to the start of the next
# cycle. The DFR change stays the same as in the cycle beta.
print("\nPeak beta (robustness check)")
for column in ["overnight", "term"]:
    beta, month = peak_beta(by_month, column, hike_start, hike_end, cut_start)
    print(f"{column} hiking peak beta: {beta:.2f} (bank peak month: {month})")

for column in ["overnight", "term"]:
    beta, month = peak_beta(by_month, column, cut_start, cut_end, new_hike_start)
    print(f"{column} cutting peak beta: {beta:.2f} (bank trough month: {month})")

# End-of-month DFR (robustness check): the monthly average splits a mid-month
# ECB decision over two months. Here the same cycle rules and betas use the DFR
# on the last day of each month instead, so a decision shows in full in the
# month it takes effect. Cycles can then end one month earlier.
print("\nEnd-of-month DFR (robustness check)")
hike_start_eom, hike_end_eom, cut_start_eom, cut_end_eom, new_hike_start_eom = find_cycles(by_month["dfr_eom"])
print(f"Hiking cycle (eom): {hike_start_eom} to {hike_end_eom}")
for column in ["overnight", "term"]:
    beta = cycle_beta(by_month, column, hike_start_eom, hike_end_eom, dfr_column="dfr_eom")
    print(f"{column} hiking beta (eom): {beta:.2f}")

print(f"Cutting cycle (eom): {cut_start_eom} to {cut_end_eom}")
for column in ["overnight", "term"]:
    beta = cycle_beta(by_month, column, cut_start_eom, cut_end_eom, dfr_column="dfr_eom")
    print(f"{column} cutting beta (eom): {beta:.2f}")

print(f"New hiking cycle (eom): {new_hike_start_eom} to {new_hike_end}")
for column in ["overnight", "term"]:
    beta = cycle_beta(by_month, column, new_hike_start_eom, new_hike_end, dfr_column="dfr_eom")
    print(f"{column} new hiking beta so far (eom): {beta:.2f}")

# Summary chart of the main result: cycle betas for the two completed cycles.
# The unfinished 2026 cycle is left out, because its beta depends strongly on
# the DFR definition (see the end-of-month check) and is not comparable.
overnight_betas = [
    cycle_beta(by_month, "overnight", hike_start, hike_end),
    cycle_beta(by_month, "overnight", cut_start, cut_end),
]
term_betas = [
    cycle_beta(by_month, "term", hike_start, hike_end),
    cycle_beta(by_month, "term", cut_start, cut_end),
]

fig, ax = plt.subplots(figsize=(8, 5))
group_centers = [0, 1]
width = 0.35
overnight_bars = ax.bar([c - width / 2 for c in group_centers], overnight_betas, width, label="Overnight deposits")
term_bars = ax.bar([c + width / 2 for c in group_centers], term_betas, width, label="Term deposits (up to 1 year)")
ax.bar_label(overnight_bars, fmt="%.2f")
ax.bar_label(term_bars, fmt="%.2f")
ax.set_xticks(group_centers, ["Hiking 2022-23", "Cutting 2024-25"])
ax.axhline(1, color="gray", linestyle="--", linewidth=0.8, label="Full pass-through")
ax.set_title("Banks pass on three quarters of ECB moves to term deposits,\na tenth to overnight")
ax.set_ylabel("Share of DFR change passed on")
ax.set_ylim(0, 1.15)
ax.legend(loc="upper center", ncol=3, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, -0.02, "Source: ECB Data Portal (FM, MIR). Cycle betas, monthly average DFR.", fontsize=8, color="gray")
fig.savefig("figures/deposit_betas.png", dpi=150, bbox_inches="tight")