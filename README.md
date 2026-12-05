# Telco Customer Churn Prediction & MLOps

End-to-End Machine Learning system for predicting customer churn (**Telco Customer Churn**) with **MLflow** experiment tracking, **FastAPI**, and **Docker**.

## Project Structure

```text
ml-churn-prediction-mlops/
├── data/
│   ├── raw/            # Raw dataset
│   └── processed/      # Processed datasets
├── notebooks/
│   └── 01_eda_and_baseline.ipynb
├── src/
│   ├── __init__.py
│   ├── preprocess.py   # Data cleaning, imputation, scaling, encoding
│   ├── train.py        # Training, cross-validation, hyperparameter tuning, MLflow
│   ├── evaluate.py     # Metrics (F1, ROC-AUC, Confusion Matrix) and plots
│   └── app.py          # FastAPI service for real-time predictions
├── tests/
│   └── test_pipeline.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Environment Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Roadmap

Track progress on the GitHub Project Board **Roadmap: Churn Prediction & MLOps**:

1. **Issue #1:** Environment Setup and Exploratory Data Analysis (EDA)
2. **Issue #2:** Build Data Preprocessing Pipeline (No Data Leakage)
3. **Issue #3:** Baseline Model and Algorithm Comparison with K-Fold Cross-Validation
4. **Issue #4:** Model Evaluation, Bias-Variance Analysis, and Hyperparameter Tuning
5. **Issue #5:** Model Packaging with FastAPI and Docker (Deployment)

## Running Tests

```bash
pytest
```

## License

This project is licensed under the [MIT License](LICENSE).
