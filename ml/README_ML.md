# CyRide ML Feature Dataset & Trained Models Guide

This `ml/` folder contains the 18 cleaned, leakage-free monthly Parquet feature files (`ml_features_2021_10.parquet` through `ml_features_2023_03.parquet`) for the **CyRide (Ames, Iowa, USA)** peak-hour unmet demand project (**HEC PakAngels AI Course — Mid Hackathon**).

## Where Are the Trained Models & Predictions?
All trained models, evaluation benchmarks, diagnostic plots, and test predictions are stored in the sibling folder **`../ml_results/`**:

### 1. `../ml_results/outputs_crowding/` — Peak-Hour Crowding Risk (`target_high_crowding`, >=85% occupancy)
- **Selected Model:** `GBDT_Blend` (`0.2 * LightGBM + 0.8 * XGBoost`), threshold `0.0758` (tuned on Validation PR-AUC only).
- **Test Metrics (Jan–Mar 2023):** `PR-AUC = 0.1858` (**+86.5%** vs LogisticRegression `0.0996`, **45.3x** vs no-skill `0.0041`), `ROC-AUC = 0.9611`, `Recall = 36.7%`, `Precision = 18.6%`, `TP = 770`.
- **Key Files:**
  - `lgb_crowding_model.joblib`, `xgb_crowding_model.json`, `catboost_crowding_model.cbm` — Trained models for Backend inference.
  - `crowding_model_metadata.json` — Exact feature list, categorical columns, blend weights, and optimal decision threshold.
  - `test_crowding_predictions.parquet` & `top_100_crowding_hotspots.csv` — Hourly risk scores and top crowding hotspots for the Dashboard.
  - `model_comparison_crowding.csv`, `test_pr_curves.png`, `shap_summary_crowding.png` — Benchmarks and SHAP explainability charts.

### 2. `../ml_results/outputs_boardings/` — Hourly Boardings Forecasting (`target_recorded_boardings`)
- **Selected Model:** `LightGBM_Tweedie` (closely matched by `XGBoost_Tweedie`).
- **Test Metrics (Jan–Mar 2023):** `MAE = 0.954` passengers/hour (**-23.9%** vs 28-day historical average `1.253`), `RMSE = 3.371` (**-36.1%**), `Peak-Hour MAE = 1.048` (**-24.8%**).
- **Key Files:**
  - `lgb_boardings_model.joblib`, `xgb_boardings_model.json`, `catboost_boardings_model.cbm` — Trained regressors.
  - `boardings_model_metadata.json` — Feature schema and selected model metadata.
  - `test_boardings_predictions.parquet` & `model_comparison_boardings.csv` — Hourly boarding forecasts and benchmark table.

### 3. Reproducible Notebooks
- `../ml_results/01_crowding_risk_modeling_final.ipynb`
- `../ml_results/02_boardings_forecasting_final.ipynb`

