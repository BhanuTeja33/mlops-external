# Real-Time Food Delivery Time Prediction System (MLOps)

End-to-end Machine Learning & MLOps project built on `food_delivery.csv`, `batch_orders.csv`, `scenario_baseline_orders.csv`, and `scenario_changed_orders.csv`.

## Architecture & Project Structure

- `src/eda.py`: Exploratory Data Analysis — missing value profiling, IQR & domain outlier detection, correlation & group breakdowns, saved to `reports/eda_summary.json`, `reports/eda_report.md`, and `reports/eda_*.png`.
- `src/preprocessing.py`: Automated `DataSanitizer`, `RawDataFrameImputer`, `FeatureEngineer` (creating 7 domain features including `estimated_travel_time_minutes`, `delivery_workload`, `preparation_delay_minutes`, `is_prep_delayed`, `prep_delay_ratio`, `condition_severity_index`, and `effective_prep_and_travel_minutes`), and `ColumnTransformer` (`StandardScaler` + `OneHotEncoder`).
- `src/train.py`: Automated ML training & evaluation pipeline comparing `RidgeRegression`, `GradientBoostingRegressor`, `XGBRegressor`, and `RandomForestRegressor` via 5-fold CV and held-out test MAE, RMSE, and R². Saves best pipeline to `models/best_model.joblib`.
- `src/batch_predict.py`: Batch prediction CLI scoring `batch_orders.csv` -> `outputs/batch_predictions.csv`.
- `src/simulate_scenarios.py`: Scenario simulation comparing `scenario_baseline_orders.csv` vs `scenario_changed_orders.csv` (and isolated traffic/weather/volume shifts) via FastAPI -> `outputs/scenario_comparison.csv` & `reports/scenario_impact.png`.
- `app/main.py`: FastAPI service exposing `/`, `/health`, `/predict`, `/batch-predict`, `/batch-predict/csv`, `/metrics`, and `/api/overview`.
- `app/logging_config.py`: Rotating file logging (`logs/app.log`) and structured JSONL prediction/error audit logging (`logs/predictions.jsonl`).
- `app/metrics.py` & `monitoring/`: Prometheus instrumentation and pre-provisioned Grafana dashboard (`monitoring/grafana/dashboards/food_delivery_dashboard.json`).

## Quickstart (Local)

1. Run the full ML pipeline (EDA -> Train -> Batch Predict -> Scenario Simulation):
   ```bash
   python run_pipeline.py
   ```
2. Start the FastAPI server + Interactive Web UI:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```
   - Web Console: http://127.0.0.1:8000/
   - Swagger API Docs: http://127.0.0.1:8000/docs
   - Prometheus Metrics: http://127.0.0.1:8000/metrics
3. Run scenario simulation against the live running server:
   ```bash
   python -m src.simulate_scenarios --url http://127.0.0.1:8000
   ```
4. Run automated tests:
   ```bash
   pytest -v
   ```

## Full Monitoring Stack (FastAPI + Prometheus + Grafana)

1. Start the FastAPI server:
   ```powershell
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```
2. Start Prometheus and Grafana via Docker Compose (scrapes `host.docker.internal:8000/metrics`):
   ```powershell
   docker compose up -d
   ```
3. Generate live traffic for Grafana charts:
   ```powershell
   python -m src.generate_live_traffic --url http://127.0.0.1:8000 --rounds 20 --delay 1.0
   ```
- FastAPI Service & UI: http://localhost:8000
- MLflow Tracking UI: http://localhost:5000 (`python -m mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000`)
- Prometheus UI: http://localhost:9090
- Grafana UI: http://localhost:3000 (credentials: `admin` / `admin`, dashboard pre-loaded under **MLOps -> Food Delivery Prediction API - MLOps Observability**)
