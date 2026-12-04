"""Single entry-point orchestrator to run EDA, training, batch prediction, and scenario simulation."""

from __future__ import annotations

from src.batch_predict import run_batch_prediction
from src.eda import run_eda
from src.simulate_scenarios import run_scenario_simulation
from src.train import train_and_evaluate


def main() -> None:
    print("1/4 Running Exploratory Data Analysis...")
    eda_summary = run_eda()
    print(f"    -> EDA done: {eda_summary['rows']} rows, {eda_summary['total_missing_cells']} missing cells.")

    print("2/4 Running Automated ML Pipeline (Preprocessing + Feature Engineering + Training)...")
    model_meta = train_and_evaluate()
    print(
        f"    -> Best model: {model_meta['model_name']} ({model_meta['model_version']}) | "
        f"Test MAE={model_meta['best_model_metrics']['test_mae']}, "
        f"RMSE={model_meta['best_model_metrics']['test_rmse']}, "
        f"R2={model_meta['best_model_metrics']['test_r2']}"
    )

    print("3/4 Running Batch Prediction on batch_orders.csv...")
    batch_stats = run_batch_prediction()
    print(
        f"    -> Batch CSV saved to {batch_stats['output_csv']} "
        f"({batch_stats['total_orders']} orders, mean={batch_stats['mean_predicted_minutes']} min)."
    )

    print("4/4 Running Scenario Simulation against FastAPI endpoints...")
    scenario_stats = run_scenario_simulation()
    print(
        f"    -> Scenario comparison saved to {scenario_stats['output_csv']} "
        f"(mean delta: +{scenario_stats['mean_delta_minutes']} min / +{scenario_stats['mean_pct_increase']}%)."
    )
    print("\nPipeline complete! Start API with: uvicorn app.main:app --host 0.0.0.0 --port 8000")


if __name__ == "__main__":
    main()
