"""Backtest the rebalancing strategies over past weekday slots (08:00, 12:00, 17:00 Paris time).

Run from the repo root:
    python scripts/evaluate_impact.py

Writes per-slot results to reports/impact_by_slot.csv and prints the average per strategy.
"""

from __future__ import annotations

import logging

import pandas as pd

from velib import analytics, optimise, predict, storage

HOURS = (8, 12, 17)
DAYS_BACK = 14
COLUMNS = ["at_risk_stations", "expected_problem_hours", "stations_served", "problem_hours_prevented", "bikes_moved"]


def weekday_slots(last: pd.Timestamp) -> list[pd.Timestamp]:
    start = (last - pd.Timedelta(days=DAYS_BACK)).tz_convert("Europe/Paris").normalize()
    end = last.tz_convert("Europe/Paris").normalize()
    slots = [d + pd.Timedelta(hours=h) for d in pd.date_range(start, end, freq="D") if d.weekday() < 5 for h in HOURS]
    return [s.tz_convert("UTC") for s in slots if s.tz_convert("UTC") <= last]


def main() -> None:
    logging.disable(logging.WARNING)
    last = storage.latest_slot()
    models = predict.load_models()
    stations = analytics.latest_stations()
    cfg = optimise.Config(solver_seconds=5)

    rows = []
    for slot in weekday_slots(last):
        try:
            forecast = predict.predict_latest(predict.history_for(slot), stations, models)
            result = optimise.compare_strategies(optimise.build_tasks(forecast, cfg), cfg)
        except Exception as exc:  # a slot with missing snapshots is skipped
            print(slot, "skipped:", exc)
            continue
        result["slot"] = slot
        rows.append(result)
        print(slot, "ok")

    df = pd.concat(rows)
    df.to_csv("reports/impact_by_slot.csv", index=False)
    print(f"\n{len(rows)} slots")
    print(df.groupby("strategy")[COLUMNS].mean().round(1).to_string())


if __name__ == "__main__":
    main()
