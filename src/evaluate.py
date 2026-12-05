"""Оценка на моделите, Bias-Variance анализ и генериране на графики.

Issue #4:
- Изчисляване на метрики: F1-score, ROC-AUC, Precision, Recall, Confusion Matrix.
- Генериране на Learning Curves (Bias-Variance Tradeoff: Underfitting vs. Overfitting).
- Запазване на графиките в `reports/figures/`.
"""

from pathlib import Path

FIGURES_DIR = Path("reports/figures")


def evaluate_model() -> None:
    """Оценява обучения модел и генерира метрики и графики."""
    raise NotImplementedError("TODO (Issue #4): Имплементирай оценката, Confusion Matrix и Learning Curves.")


if __name__ == "__main__":
    evaluate_model()
