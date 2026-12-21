# Rebalancing impact (backtest)

32 weekday slots (08:00, 12:00, 17:00 Paris time, 2026-12-07 to 2026-12-21), 3 trucks x 20 bikes, 2-hour shift, OR-Tools time limit 5 s.
Each slot has 60 candidate at-risk stops (the solver cap) worth 55.0 expected problem-hours on average.

| Strategy | Stations served | Problem-hours prevented | Share of 55.0 | Bikes moved |
|---|---|---|---|---|
| No action | 0.0 | 0.0 | 0% | 0.0 |
| Random order (avg of 20) | 10.2 | 9.3 | 17% | 87.4 |
| Greedy (best value per minute) | 17.2 | 15.7 | 29% | 146.0 |
| OR-Tools routing | 16.9 | 15.4 | 28% | 149.1 |

Reproduce: `python scripts/evaluate_impact.py`. The script also writes per-slot results to `reports/impact_by_slot.csv` (not committed).
