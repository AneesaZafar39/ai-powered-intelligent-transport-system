# Product Requirements Document (PRD)

## 1. Project Information

**Project:** AI-Powered Intelligent Transport System  
**Subtitle:** Passenger Demand Forecasting and Smart Capacity Allocation  
**Event:** HEC PakAngels AI Course — Mid Hackathon  
**Category:** Civil Engineering — Transportation Engineering  
**Team Size:** 6

## 2. Problem Statement

Public transport operators face changing passenger demand and localized crowding. Without useful demand forecasts and operational analytics, planners may struggle to identify busy stops and periods or make informed capacity-allocation decisions.

This project demonstrates a data-driven platform for analyzing passenger demand, estimating crowding risk, and supporting transport planning.

## 3. Project Objectives

- Analyze historical passenger boarding and transport data.
- Forecast hourly passenger boardings.
- Identify and estimate high-crowding risk.
- Visualize transport demand and hotspots.
- Support capacity-relief planning.
- Demonstrate a passenger-monitoring hardware prototype.
- Establish a foundation for future real-time transport monitoring.

## 4. Target Users

- Public transport planners.
- Transit operations managers.
- Dispatch and scheduling teams.
- Transportation engineering students and researchers.
- Smart mobility and ITS stakeholders.

## 5. Proposed Solution

The system combines four components:

### 5.1 Passenger Demand Forecasting

Uses historical passenger-counting records and machine learning to estimate hourly passenger boardings.

### 5.2 Crowding Risk Prediction

Classifies stop-hour observations according to the project's high-crowding target, defined as occupancy of at least 85%.

### 5.3 Analytics Dashboard

Provides a browser-based interface for viewing demand patterns, crowding hotspots, model performance and capacity-relief planning information.

### 5.4 Passenger Monitoring Prototype

Demonstrates an ESP32-based passenger-monitoring concept through simulation and hardware design materials. Live integration with the application is future work unless separately verified.

## 6. Dataset and Case Study

The current ML demonstration uses historical CyRide public bus network data from Ames, Iowa, USA.

**Study period:** October 2021 to March 2023.

The dataset is a historical case study. The model results are not validated for Pakistani transport networks and do not represent live passenger conditions.

## 7. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The application shall provide a browser-based dashboard. |
| FR-02 | The backend shall expose documented API endpoints. |
| FR-03 | The system shall display historical passenger-demand information. |
| FR-04 | The system shall display crowding-risk analytics. |
| FR-05 | The system shall display passenger-boardings forecasts. |
| FR-06 | The dashboard shall provide crowding hotspot information. |
| FR-07 | The dashboard shall display available model benchmarks. |
| FR-08 | The system shall provide capacity-relief planning functionality. |
| FR-09 | The project shall document its passenger-monitoring prototype. |

## 8. Non-Functional Requirements

- Clear and understandable dashboard interface.
- Maintainable Python backend.
- Reproducible data and model documentation.
- Chronological model validation.
- Appropriate handling of missing or unavailable data.
- Secure management of deployment credentials.
- Clear disclosure of prototype and integration limitations.

## 9. Technology Stack

- Python
- FastAPI
- Pandas and NumPy
- PyArrow and Parquet
- LightGBM, XGBoost and CatBoost
- Jupyter Notebook
- HTML, CSS and JavaScript
- Bootstrap and Chart.js
- ESP32, Proteus and Wokwi

## 10. Existing Model Evaluation

### Crowding Classification

- Eligible stop-hours: 3,055,001
- Selected model: 0.2 LightGBM + 0.8 XGBoost
- Test PR-AUC: 0.1858
- Test ROC-AUC: 0.9611
- No-skill baseline: 0.0041

### Boardings Forecasting

- Eligible stop-hours: 3,303,456
- Selected model: LightGBM Tweedie
- Test MAE: 0.954
- Test RMSE: 3.371

These are historical case-study evaluation results, not guaranteed production performance.

## 11. Scope

### Included

- Historical data analytics.
- Passenger demand forecasting.
- Crowding-risk classification.
- Interactive dashboard.
- Model evaluation and documentation.
- Passenger-monitoring prototype materials.
- Capacity-relief planning demonstration.

### Future Enhancements

- Validate models with Pakistani public transport data.
- Integrate live passenger-counting sensors.
- Add authenticated real-time telemetry.
- Connect operational GTFS feeds.
- Improve deployment monitoring and security.
- Evaluate the system with transport operators.

## 12. Constraints and Assumptions

- Current model results depend on the available historical CyRide case-study data.
- Current dashboard analytics may use precomputed results.
- GTFS schedules alone do not provide actual passenger counts or occupancy.
- The sensor prototype is not assumed to be connected live.
- Model performance may change significantly on another transport network.
- Public deployment depends on data, software and third-party licensing permissions.

## 13. Acceptance Criteria

The project is considered ready for demonstration when:

1. The backend starts successfully.
2. The dashboard loads in a browser.
3. Available analytics endpoints return valid responses.
4. Historical crowding and boardings results are displayed correctly.
5. Model benchmark information is accessible.
6. The README explains installation and usage.
7. The PRD and relevant technical documentation are included.
8. Third-party credits and applicable licence notices are preserved.

## 14. Expected Outcome

A functional demonstration of an AI-powered intelligent transport analytics platform that combines historical passenger-demand forecasting, crowding-risk analysis, dashboard visualization and a passenger-monitoring prototype concept.

---

**Document:** Product Requirements Document  
**Project:** AI-Powered Intelligent Transport System  
**Event:** HEC PakAngels AI Course — Mid Hackathon
