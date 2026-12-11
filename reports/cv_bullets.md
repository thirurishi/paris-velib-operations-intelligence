# CV bullets (auto-filled with real numbers)

- Built an automated pipeline collecting live data from 1,506 Vélib' stations every 15 minutes (5.0 million records over 37 days) with Python, GitHub Actions, Parquet and DuckDB.
- Found that 20 stations cause 10% of the network's 1,514 daily empty-station hours (SQL/DuckDB, Power BI).
- Forecast station availability 2 hours ahead with LightGBM, reducing error by 13% vs. a persistence baseline; explained drivers with SHAP.
- Designed an OR-Tools truck rebalancing planner (vehicle routing with capacity and time limits), delivered as a live Streamlit app and a Power BI dashboard.
