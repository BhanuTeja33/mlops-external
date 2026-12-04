# Step-by-Step Setup & Faculty Demonstration Guide

This guide walks you through running every component of the **Real-Time Food Delivery Time Prediction System** on your Windows machine to demonstrate project completion to faculty.

---

## Step 1: Verify Python Environment & Run the Full ML Pipeline

Open **PowerShell** in the project folder:
```powershell
cd "C:\Users\velpu\Downloads\Mlops external set6"
```

Run the automated end-to-end pipeline (EDA -> Preprocessing & Feature Engineering -> Multi-Model Training + MLflow Logging -> Batch Prediction -> Scenario Simulation):
```powershell
python run_pipeline.py
```

**Proof artifacts generated:**
- EDA Report & Plots: `reports/eda_report.md`, `reports/eda_summary.json`, `reports/eda_*.png`
- Model Artifacts & Comparison: `models/best_model.joblib`, `models/model_comparison.csv`, `models/model_metadata.json`, `reports/model_evaluation_*.png`
- Batch Predictions (60 orders): `outputs/batch_predictions.csv`
- Scenario Shift Results: `outputs/scenario_comparison.csv`, `reports/scenario_impact.png`

---

## Step 2: Launch & Demonstrate the Jupyter Notebook

> Note: On Windows systems with Application Control policies blocking `.exe` shims (such as `jupyter.exe`), launch Jupyter via Python modules directly:
```powershell
python -m notebook notebooks/food_delivery_end_to_end.ipynb
```
*(Or open `notebooks/food_delivery_end_to_end.ipynb` directly in VS Code / Antigravity IDE and select the Python 3.13 kernel to run all cells interactively.)*

---

## Step 3: Launch MLflow Tracking UI (Experiment & Model Proof)

In a new PowerShell window inside the project folder, start the MLflow Tracking UI pointing to the local SQLite tracking database (`mlflow.db`):
```powershell
python -m mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000
```
Open **http://127.0.0.1:5000** in your browser to show faculty:
- Experiment **`Food-Delivery-Time-Prediction`**
- All 4 trained models (`RidgeRegression`, `GradientBoostingRegressor`, `XGBRegressor`, `RandomForestRegressor`)
- Logged parameters, `cv_mae`, `cv_rmse`, `cv_r2`, `test_mae`, `test_rmse`, `test_r2`
- Saved model artifact & evaluation charts on the winning run (`best_model = true`).

---

## Step 4: Start the FastAPI Deployment & Interactive Web Console

In a PowerShell window inside the project folder:
```powershell
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```
Open these URLs to demonstrate the deployed service:
- **Interactive MLOps Web Console**: http://127.0.0.1:8000/
- **Swagger / OpenAPI Docs**: http://127.0.0.1:8000/docs
- **Health Endpoint**: http://127.0.0.1:8000/health
- **Prometheus Metrics Endpoint**: http://127.0.0.1:8000/metrics

Simulate live operational shifts (traffic, weather, concurrent orders) against the running API:
```powershell
python -m src.simulate_scenarios --url http://127.0.0.1:8000
```
Check application & prediction audit logs generated in:
- `logs/app.log`
- `logs/predictions.jsonl`

---

## Step 5: Launch Prometheus & Grafana Monitoring Stack (Docker Desktop)

1. Ensure **Docker Desktop** is running (green whale icon in taskbar; check `docker info`).
2. Keep the FastAPI server running on `0.0.0.0:8000` (`python -m uvicorn app.main:app --host 0.0.0.0 --port 8000`), then start Prometheus & Grafana from the workspace folder:
   ```powershell
   docker compose up -d
   ```
   *(Prometheus scrapes `host.docker.internal:8000/metrics` every 5 seconds.)*
3. Generate live API traffic (single predictions, batch predictions, and periodic `422` error checks so error panels light up):
   ```powershell
   python -m src.generate_live_traffic --url http://127.0.0.1:8000 --rounds 20 --delay 1.0
   ```
4. Open Monitoring UIs:
   - **Prometheus Targets & Queries**: http://localhost:9090 (check **Status -> Targets** shows `food-delivery-api` UP)
   - **Grafana Dashboard**: http://localhost:3000
     - Login: **`admin`** / **`admin`**
     - Go to **Dashboards -> MLOps -> Food Delivery Prediction API - MLOps Observability**
     - Panels displayed: Model Status, Total Requests, Total Predictions, Total Errors, Test R², Request Rate, p50/p95 Latency, Error Rate, Predicted ETA trends, Traffic & Weather breakdown.

---

## Step 6: Run Automated Test Suite

```powershell
python -m pytest -v
```
Expected result: **5 passed** covering data sanitization, feature engineering, model performance, batch CSV scoring, FastAPI endpoints, logging, Prometheus metrics, and scenario sensitivity.

---

## Step 7: Push Complete Project to GitHub

1. Create a new empty repository on GitHub (e.g., `food-delivery-mlops`) without README/gitignore.
2. In PowerShell inside the project folder, run:
   ```powershell
   git status
   git add .
   git commit -m "Complete End-to-End Food Delivery Time Prediction MLOps System"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/<YOUR_REPO_NAME>.git
   git push -u origin main
   ```
   *(If Git asks for author identity on first commit, run `git config user.name "Your Name"` and `git config user.email "you@example.com"` first.)*
