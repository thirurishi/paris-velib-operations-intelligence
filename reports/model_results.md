# Forecasting results

_Trained 2026-12-21T11:21:23+00:00 UTC on data from 2026-11-05 23:00:00+00:00 to 2026-12-13 21:45:00+00:00; tested on 2026-12-14 00:00:00+00:00 → 2026-12-21 11:00:00+00:00 (1,052,302 station-slots). Time-based split, never random._

## Bikes available in 1h / 2h (MAE, lower is better)

| Horizon | Method | MAE (bikes) | vs persistence |
|---|---|---|---|
| +1h | Persistence (same as now) | 1.66 | +0.0% |
| +1h | Seasonal (last week, else yesterday) | 6.04 | +263.1% |
| +1h | LightGBM | 1.50 | -9.5% |
| +2h | Persistence (same as now) | 2.55 | +0.0% |
| +2h | Seasonal (last week, else yesterday) | 6.04 | +136.5% |
| +2h | LightGBM | 2.10 | -17.6% |

## Shortage alerts within 2h

| Event | Method | Base rate | Precision | Recall | Avg precision | Alerts / slot |
|---|---|---|---|---|---|---|
| empty_2h | Rule: <= 2 now | 11.2% | 0.50 | 0.77 | 0.41 | 255.5 |
| empty_2h | LightGBM | 11.2% | 0.76 | 0.58 | 0.764 | 126.3 |
| full_2h | Rule: <= 2 now | 6.0% | 0.51 | 0.72 | 0.386 | 123.9 |
| full_2h | LightGBM | 6.0% | 0.78 | 0.56 | 0.755 | 62.9 |

## What drives the predictions

![SHAP](../docs/img/shap_bikes_2h.png)
![SHAP](../docs/img/shap_empty_2h.png)
