"""FastAPI service for real-time churn predictions.

Issue #5:
- Validate input payloads with Pydantic.
- Expose a `/predict` endpoint returning the predicted class and churn probability as JSON.
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Telco Customer Churn Prediction API",
    description="Real-time API for predicting customer churn probability.",
    version="0.1.0",
)


class CustomerFeatures(BaseModel):
    """TODO (Issue #5): Define customer input fields matching the dataset schema."""

    tenure: int
    monthly_charges: float
    total_charges: float


class PredictionResponse(BaseModel):
    """Prediction response schema."""

    churn_prediction: int
    churn_probability: float


@app.get("/health")
def health_check() -> dict[str, str]:
    """Service health check endpoint."""
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(features: CustomerFeatures) -> PredictionResponse:
    """TODO (Issue #5): Load the trained model and return a real prediction."""
    raise NotImplementedError("TODO (Issue #5): Implement the /predict endpoint using the trained model.")
