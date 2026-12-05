# Telco Customer Churn Prediction & MLOps

End-to-End Machine Learning система за предсказване на напускащи клиенти (**Telco Customer Churn**) с **MLflow** проследяване, **FastAPI** и **Docker**.

## Структура на проекта

```text
ml-churn-prediction-mlops/
├── data/
│   ├── raw/            # Суров dataset
│   └── processed/      # Обработени данни
├── notebooks/
│   └── 01_eda_and_baseline.ipynb
├── src/
│   ├── __init__.py
│   ├── preprocess.py   # Почистване, Imputation, Scaling, Encoding
│   ├── train.py        # Обучение, Cross-Validation, Hyperparameter Tuning, MLflow
│   ├── evaluate.py     # Метрики (F1, ROC-AUC, Confusion Matrix) и графики
│   └── app.py          # FastAPI сървис за прогнози в реално време
├── tests/
│   └── test_pipeline.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Настройка на средата

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Roadmap (Стъпки за разработка)

Проследявай прогреса в GitHub Project Board-а **Roadmap: Churn Prediction & MLOps**:

1. **Issue #1:** Настройка на средата и Exploratory Data Analysis (EDA)
2. **Issue #2:** Изграждане на Data Preprocessing Pipeline (без Data Leakage)
3. **Issue #3:** Baseline модел и сравнение на алгоритми с K-Fold Cross-Validation
4. **Issue #4:** Оценка на моделите, Bias-Variance анализ и Hyperparameter Tuning
5. **Issue #5:** Опаковане на модела с FastAPI и Docker (Deployment)

## Стартиране на тестове

```bash
pytest
```

## Лиценз

Този проект се разпространява под [MIT License](LICENSE).
