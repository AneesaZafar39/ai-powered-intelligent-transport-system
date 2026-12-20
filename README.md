# AI-Powered Intelligent Transport System

## Passenger Demand Forecasting and Smart Capacity Allocation

**Event:** HEC PakAngels AI Course — Mid Hackathon  
**Category:** Civil Engineering — Transportation Engineering  
**Team Members:** 6

## 1. Project Overview

Public transport networks experience changing passenger demand and localized crowding. This project demonstrates an AI-powered transport analytics platform designed to help transport planners understand passenger demand, identify potential crowding hotspots, and support better capacity-allocation decisions.

The platform combines historical passenger-counting data, GTFS-related transport information, machine learning, an interactive dashboard, and an experimental passenger-monitoring hardware prototype.

### Main Components

1. **Passenger Crowding Risk Prediction**
   - Predicts high-crowding risk using historical transport data.
   - High crowding is defined by the project target as occupancy of at least 85%.
   - Uses a gradient-boosted model blend of LightGBM and XGBoost.

2. **Passenger Boardings Forecasting**
   - Forecasts hourly recorded passenger boardings.
   - Uses a LightGBM Tweedie model to handle demand patterns with many zero values.

3. **Interactive Transport Analytics Dashboard**
   - FastAPI backend.
   - Bootstrap and Chart.js frontend.
   - Displays demand patterns, crowding hotspots, model benchmarks, and capacity-relief planning information.

4. **Smart Passenger Monitoring Prototype**
   - ESP32-based passenger-monitoring concept.
   - Includes Proteus and Wokwi simulation materials.
   - Proposed sensor-to-backend telemetry interface.
   - This is a prototype and proposed integration, not a confirmed live connection to the dashboard.

## 2. Case Study and Dataset

The machine-learning demonstration uses the **CyRide public bus network in Ames, Iowa, USA**.

**Historical study period:** October 2021 – March 2023.

The dataset and results are a historical case study. They must not be interpreted as live passenger measurements or as validated predictions for Pakistani transport networks.

## 3. Machine Learning Results

### Crowding Risk Classification

- Eligible stop-hours: 3,055,001
- Selected model: GBDT blend
- Blend: 0.2 LightGBM + 0.8 XGBoost
- Test PR-AUC: 0.1858
- Test ROC-AUC: 0.9611
- No-skill PR-AUC baseline: 0.0041
- Lift over baseline: approximately 45.3×

### Passenger Boardings Forecasting

- Eligible stop-hours: 3,303,456
- Selected model: LightGBM Tweedie
- Tweedie variance power: 1.3
- Test MAE: 0.954
- Test RMSE: 3.371

These are historical test-set results from the existing CyRide case study, not guarantees of performance on other transport networks.

## 4. Validation Protocol

The historical dataset uses a chronological split:

| Dataset | Period | Purpose |
|---|---|---|
| Training | Oct 2021 – Sep 2022 | Model training |
| Validation | Oct 2022 – Dec 2022 | Model selection and tuning |
| Testing | Jan 2023 – Mar 2023 | Final evaluation |

The project documentation describes the feature preparation and leakage-control procedures.

## 5. Technology Stack

- Python
- FastAPI
- Pandas and NumPy
- PyArrow and Parquet
- LightGBM
- XGBoost
- CatBoost
- Jupyter Notebook
- HTML, CSS and JavaScript
- Bootstrap
- Chart.js
- ESP32 hardware prototyping
- Proteus and Wokwi simulation

## 6. Project Structure

```text
Intelligent Transport System/
├── backend/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   └── index.html
├── dashboard/
│   └── hourly_demand_*.parquet
├── ml/
│   ├── ml_features_*.parquet
│   └── README_ML.md
├── ml_results/
│   ├── 01_crowding_risk_modeling_final.ipynb
│   ├── 02_boardings_forecasting_final.ipynb
│   ├── outputs_crowding/
│   └── outputs_boardings/
├── documentation/
├── Prototype/
├── scripts/
├── manifest_cleaned.csv
├── README.md
└── README_CLEANED.md
```

## 7. Local Installation and Setup

### Requirements

- Python 3.10 or compatible version
- pip

### Install dependencies

From the project root:

```powershell
python -m venv .venv
```

Activate the environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install backend requirements:

```powershell
pip install -r backend\requirements.txt
```

### Run the application

```powershell
cd backend
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Open the dashboard:

`http://127.0.0.1:8000/dashboard`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

Keep the terminal running while using the application.

## 8. API

The backend provides dashboard and analytics endpoints. The available routes should be checked against the running API documentation at `/docs`.

The existing project includes endpoints for dashboard serving, overview statistics, hotspots, crowding predictions, boardings forecasts, hourly profiles, metadata options, model benchmarks, and dispatch-relief calculations.

Any sensor-reading endpoint or telemetry contract must be treated as proposed unless a working authenticated integration is verified.

## 9. Limitations and Future Improvements

- Connect independent passenger-counting sensors to the backend.
- Validate models using local Pakistani public transport data.
- Integrate updated operational datasets and schedules.
- Improve deployment security and API authentication.
- Evaluate model performance on additional transport networks.
- Develop real-time monitoring and operational alerting.

## 10. Team

**HEC PakAngels AI Course — Mid Hackathon**

1. Team Member 1
2. Team Member 2
3. Team Member 3
4. Team Member 4
5. Team Member 5
6. Team Member 6

## 11. Data, Attribution and Licensing

This project builds upon existing datasets, code, research materials, and prototype resources.

Before public redistribution, retain the original applicable licence files, copyright notices, dataset citations, and third-party acknowledgements. Do not remove attribution or imply ownership of third-party work.

Refer to the relevant source documentation and licence notices included with the project.

---

**Project:** AI-Powered Intelligent Transport System  
**Event:** HEC PakAngels AI Course — Mid Hackathon
