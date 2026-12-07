# Forecasting results

_Trained 2026-12-07T14:15:55+00:00 UTC on data from 2026-11-05 23:00:00+00:00 to 2026-11-29 21:45:00+00:00; tested on 2026-11-30 00:00:00+00:00 → 2026-12-07 14:00:00+00:00 (1,094,553 station-slots). Time-based split, never random._

## Bikes available in 1h / 2h (MAE, lower is better)

| Horizon | Method | MAE (bikes) | vs persistence |
|---|---|---|---|
| +1h | Persistence (same as now) | 1.71 | +0.0% |
| +1h | Seasonal (last week, else yesterday) | 5.90 | +245.6% |
| +1h | LightGBM | 1.66 | -2.7% |
| +2h | Persistence (same as now) | 2.64 | +0.0% |
| +2h | Seasonal (last week, else yesterday) | 5.90 | +123.8% |
| +2h | LightGBM | 2.30 | -12.8% |

## Shortage alerts within 2h

| Event | Method | Base rate | Precision | Recall | Avg precision | Alerts / slot |
|---|---|---|---|---|---|---|
| empty_2h | Rule: <= 2 now | 9.7% | 0.47 | 0.77 | 0.382 | 237.0 |
| empty_2h | LightGBM | 9.7% | 0.77 | 0.56 | 0.757 | 105.9 |
| full_2h | Rule: <= 2 now | 6.5% | 0.53 | 0.72 | 0.396 | 132.5 |
| full_2h | LightGBM | 6.5% | 0.78 | 0.57 | 0.766 | 70.6 |

## What drives the predictions

![SHAP](../docs/img/shap_bikes_2h.png)
![SHAP](../docs/img/shap_empty_2h.png)
