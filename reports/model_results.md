# Forecasting results

_Trained 2026-12-14T20:06:10+00:00 UTC on data from 2026-11-05 23:00:00+00:00 to 2026-12-06 21:45:00+00:00; tested on 2026-12-07 00:00:00+00:00 → 2026-12-14 19:45:00+00:00 (1,128,563 station-slots). Time-based split, never random._

## Bikes available in 1h / 2h (MAE, lower is better)

| Horizon | Method | MAE (bikes) | vs persistence |
|---|---|---|---|
| +1h | Persistence (same as now) | 1.68 | +0.0% |
| +1h | Seasonal (last week, else yesterday) | 5.86 | +248.1% |
| +1h | LightGBM | 1.53 | -9.3% |
| +2h | Persistence (same as now) | 2.59 | +0.0% |
| +2h | Seasonal (last week, else yesterday) | 5.86 | +126.3% |
| +2h | LightGBM | 2.10 | -18.7% |

## Shortage alerts within 2h

| Event | Method | Base rate | Precision | Recall | Avg precision | Alerts / slot |
|---|---|---|---|---|---|---|
| empty_2h | Rule: <= 2 now | 10.5% | 0.49 | 0.77 | 0.405 | 246.6 |
| empty_2h | LightGBM | 10.5% | 0.76 | 0.58 | 0.765 | 121.4 |
| full_2h | Rule: <= 2 now | 6.4% | 0.52 | 0.72 | 0.397 | 132.3 |
| full_2h | LightGBM | 6.4% | 0.75 | 0.61 | 0.766 | 77.8 |

## What drives the predictions

![SHAP](../docs/img/shap_bikes_2h.png)
![SHAP](../docs/img/shap_empty_2h.png)
