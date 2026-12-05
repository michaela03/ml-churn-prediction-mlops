"""FastAPI сървис за прогнози в реално време.

Issue #5:
- Валидация на входните данни с Pydantic.
- `/predict` endpoint, връщащ JSON прогноза и вероятност за напускане (Churn).
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Telco Customer Churn Prediction API",
    description="API за предсказване на вероятността за напускане на клиенти.",
    version="0.1.0",
)


class CustomerFeatures(BaseModel):
    """TODO (Issue #5): Дефинирай входните полета на клиента според dataset-а."""

    tenure: int
    monthly_charges: float
    total_charges: float


class PredictionResponse(BaseModel):
    """Схема за отговора от прогнозата."""

    churn_prediction: int
    churn_probability: float


@app.get("/health")
def health_check() -> dict[str, str]:
    """Проверка на състоянието на услугата."""
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(features: CustomerFeatures) -> PredictionResponse:
    """TODO (Issue #5): Зареди обучения модел и върни реална прогноза."""
    raise NotImplementedError("TODO (Issue #5): Имплементирай /predict endpoint-а с обучения модел.")
