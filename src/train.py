"""Обучение на модели, Cross-Validation, Hyperparameter Tuning и MLflow проследяване.

Issue #3:
- Baseline модел (Logistic Regression).
- Сравнение на Random Forest, XGBoost и LightGBM чрез 5-Fold Stratified Cross-Validation.
- Логване на параметри, метрики и модели в MLflow.

Issue #4:
- Hyperparameter Tuning с RandomizedSearchCV или Optuna (фокус върху F1-score и ROC-AUC).
- Запазване на финалния модел.
"""


def train_and_compare_models() -> None:
    """Обучава и сравнява модели с 5-Fold Stratified CV и MLflow."""
    raise NotImplementedError("TODO (Issue #3): Имплементирай обучението и MLflow експериментите.")


def tune_best_model() -> None:
    """Извършва Hyperparameter Tuning на най-добрия модел."""
    raise NotImplementedError("TODO (Issue #4): Имплементирай Hyperparameter Tuning.")


if __name__ == "__main__":
    train_and_compare_models()
