"""Model Training, Cross-Validation, Hyperparameter Tuning, and MLflow Tracking.

Issue #3:
- Train a Logistic Regression baseline model.
- Compare Random Forest, XGBoost, and LightGBM using 5-Fold Stratified Cross-Validation.
- Log parameters, metrics, and model artifacts with MLflow.

Issue #4:
- Perform hyperparameter tuning with RandomizedSearchCV or Optuna (focusing on F1-score and ROC-AUC).
- Save the final tuned model.
"""


def train_and_compare_models() -> None:
    """Train and compare models using 5-Fold Stratified CV and MLflow tracking."""
    raise NotImplementedError("TODO (Issue #3): Implement model training and MLflow experiments.")


def tune_best_model() -> None:
    """Tune hyperparameters for the best-performing model."""
    raise NotImplementedError("TODO (Issue #4): Implement hyperparameter tuning.")


if __name__ == "__main__":
    train_and_compare_models()
