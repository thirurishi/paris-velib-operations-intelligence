# Forecasting results

_Trained 2026-11-30T14:29:00+00:00 UTC on data from 2026-11-05 23:00:00+00:00 to 2026-11-22 21:45:00+00:00; tested on 2026-11-23 00:00:00+00:00 → 2026-11-30 14:15:00+00:00 (1,077,719 station-slots). Time-based split, never random._

## Bikes available in 1h / 2h (MAE, lower is better)

| Horizon | Method | MAE (bikes) | vs persistence |
|---|---|---|---|
| +1h | Persistence (same as now) | 1.58 | +0.0% |
| +1h | Seasonal (last week, else yesterday) | 5.84 | +268.6% |
| +1h | LightGBM | 1.54 | -3.0% |
| +2h | Persistence (same as now) | 2.45 | +0.0% |
| +2h | Seasonal (last week, else yesterday) | 5.83 | +138.2% |
| +2h | LightGBM | 2.10 | -14.1% |

## Shortage alerts within 2h

| Event | Method | Base rate | Precision | Recall | Avg precision | Alerts / slot |
|---|---|---|---|---|---|---|
| empty_2h | Rule: <= 2 now | 9.8% | 0.48 | 0.79 | 0.396 | 240.3 |
| empty_2h | LightGBM | 9.8% | 0.82 | 0.52 | 0.763 | 92.2 |
| full_2h | Rule: <= 2 now | 6.2% | 0.52 | 0.73 | 0.395 | 129.4 |
| full_2h | LightGBM | 6.2% | 0.83 | 0.54 | 0.772 | 60.1 |

## What drives the predictions

![SHAP](../docs/img/shap_bikes_2h.png)
![SHAP](../docs/img/shap_empty_2h.png)
