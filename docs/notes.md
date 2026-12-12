# Project notes (input for the README)

## Methodology
- Policy rate = DFR from 2022 on. ECB corridor: MLF (ceiling), MRO (middle), DFR (floor).
  Before 2008 reserves were scarce and market rates tracked the MRO. After 2008
  (full allotment, LTROs, QE from 2015) excess liquidity pushed market rates to the
  DFR (floor system). ECB confirmed steering via the DFR in its 2024 framework review.
- Evidence in our data: Jan 2000 term deposit rate 3.17% vs DFR 2.00% (MRO 3.00%).
- Study period fixed to 2022-01 to 2026-09 so results stay reproducible.
  2022: DFR binding, rates moved strongly, first ECB hike in 11 years (July 2022),
  H1 2022 shows the pre-hike baseline.
- Daily DFR converted to monthly averages: MIR new-business rates are averages over
  all contracts in the month (like-for-like). Sep 2026 average 2.375 shows the hike
  took effect mid-month (16 Sep), not on the decision day (10 Sep).
- Series: German households, new business, overnight deposits and deposits up to 1 year.
  Merged on month (inner join).
- Deposit beta = change in bank rate / change in DFR over a cycle window.
  Windows are found from the data by rules, not chosen by hand:
  - Hiking: last month at the pre-hike low -> first month at the peak
  - Cutting: last month at the peak -> first month at the post-peak low
  - New hikes 2026: last month at the post-cut low -> end of study period (unfinished)
- Same window for all series (cycle beta) to keep betas comparable; peak beta
  (each series' own peak) considered as a robustness check.

## Findings
- Hiking 2022-06 to 2023-10: overnight beta 0.13, term beta 0.72
- Cutting 2024-05 to 2025-07: overnight beta 0.08, term beta 0.75
- Term deposits: no clear asymmetry (about three quarters passed on both ways).
- Overnight rates barely moved in either direction.
- Example: on EUR 10,000 in overnight deposits, full pass-through of the 4.5 pp hike
  would mean about EUR 450 more interest per year; actual was about EUR 60.
- Anticipation: term rates moved before the ECB (rose mid-2022, fell from late 2023
  while the DFR was still at 4%).
- Overnight rates were slightly negative in early 2022 (Verwahrentgelte).
- New hiking cycle 2026-05 to 2026-09 (unfinished, beta so far):
  overnight 0.11, term 1.04
- Overnight beta is low in all three cycles (0.08 to 0.13): the most robust finding.
- Term beta above 1 in 2026: likely expectations (1-year deposits price in further
  hikes) plus noise from a small DFR change (0.375 pp). With the end-of-month DFR it is
  0.78, so the value above 1 depends on the averaging. Not comparable to completed cycles.
- Hypothesis (not testable with this data): after the 2022-23 shock savers may have
  become more rate-sensitive, increasing competition for term deposits.
- Lag analysis (correlation of monthly changes, DFR shifted by k months, k = -3..6):
  - Term deposits react fast: peak at k = 0 (0.89), almost as high at k = -2 and -1 (0.81–0.82),
    consistent with anticipation of ECB moves.
  - Overnight deposits react slowly: correlation rises with k, plateau around k = 3–6, peak k = 4 (0.70).
  - Correlation measures timing, not size: overnight moves late AND little (beta ~0.1).
  - Curves are broad, not sharp: consecutive DFR moves and monthly averaging spread the
    signal across several k. Indicator, not exact measurement.
- Robustness, peak beta (bank rate measured at its own peak/trough instead of at the DFR turning point):
  - Hiking: overnight 0.14 (peak 2024-01, 3 months after the DFR peak), term 0.73 (peak 2023-11, 1 month after).
    Cycle betas were 0.13 and 0.72.
  - Cutting: same as cycle betas (overnight 0.08, term 0.75); both troughs in 2025-07, the month the DFR reached its low.
  - Peak months agree with the lag analysis: term fast, overnight about 3 months behind.
  - Conclusion: cycle betas do not understate pass-through; the main finding is robust.
  - Observation (one cycle only): overnight kept rising for 3 months after hikes stopped but stopped falling
    when cuts stopped. Possible asymmetry, not tested.
- Robustness, end-of-month DFR (same cycle rules, DFR on the last day of each month):
  - Cycles end one month earlier (hiking 2022-06 to 2023-09, cutting 2024-05 to 2025-06),
    because mid-month ECB decisions show in full in the month they take effect.
  - Overnight betas unchanged (hiking 0.13, cutting 0.07); term betas 0.03-0.04 lower
    (hiking 0.68, cutting 0.72).
  - Part of the lower term betas is a timing mismatch: the end-of-month DFR counts a
    mid-month hike in full, while the bank's monthly average reflects it only for part
    of the month. Monthly averages stay the main measure (like-for-like).
  - 2026 beta so far is very sensitive: term 1.04 (average) vs 0.78 (end of month),
    overnight 0.11 vs 0.08, because the DFR change is small (0.375 vs 0.50 pp).
  - Conclusion: completed-cycle findings are robust (term about 70-75%, overnight about 10%).
- Summary chart (figures/deposit_betas.png): cycle betas for the two completed cycles.
  The 2026 cycle is left out because its beta depends on the DFR definition.

## Limitations
- "Overnight deposits" include current accounts (Girokonto), many at 0%: the
  average is lower than advertised Tagesgeld offers and the beta is diluted.
- For overnight deposits the ECB measures "new business" as the rate on all existing
  balances, so this series reflects the stock, not new offers.
- Latest months are provisional (OBS_STATUS "P") and may be revised; bank data
  arrive about 2 months after the reference month.
- 2026 hiking cycle is unfinished: beta so far, noisy (small DFR change, lag) and sensitive
  to the DFR definition (term 1.04 with the monthly average, 0.78 with the end-of-month DFR).
- Germany only.

## Data quirks (outside the study period)
- Jan 1999: DFR 2.75% from 4 to 21 Jan (transitional narrow corridor at euro launch).
- German MIR series start in Jan 2000.