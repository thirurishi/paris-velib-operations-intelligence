# Forecasting results

_Trained 2026-12-28T12:35:09+00:00 UTC on data from 2026-11-05 23:00:00+00:00 to 2026-12-20 21:45:00+00:00; tested on 2026-12-21 00:00:00+00:00 → 2026-12-28 12:15:00+00:00 (946,694 station-slots). Time-based split, never random._

## Bikes available in 1h / 2h (MAE, lower is better)

| Horizon | Method | MAE (bikes) | vs persistence |
|---|---|---|---|
| +1h | Persistence (same as now) | 1.14 | +0.0% |
| +1h | Seasonal (last week, else yesterday) | 7.15 | +526.4% |
| +1h | LightGBM | 1.14 | +0.2% |
| +2h | Persistence (same as now) | 1.73 | +0.0% |
| +2h | Seasonal (last week, else yesterday) | 7.13 | +313.5% |
| +2h | LightGBM | 1.69 | -2.0% |

## Shortage alerts within 2h

| Event | Method | Base rate | Precision | Recall | Avg precision | Alerts / slot |
|---|---|---|---|---|---|---|
| empty_2h | Rule: <= 2 now | 6.4% | 0.42 | 0.85 | 0.364 | 194.3 |
| empty_2h | LightGBM | 6.4% | 0.68 | 0.66 | 0.746 | 93.3 |
| full_2h | Rule: <= 2 now | 4.8% | 0.49 | 0.80 | 0.396 | 118.2 |
| full_2h | LightGBM | 4.8% | 0.78 | 0.60 | 0.764 | 55.3 |

## What drives the predictions

![SHAP](../docs/img/shap_bikes_2h.png)
![SHAP](../docs/img/shap_empty_2h.png)
