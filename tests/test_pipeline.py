"""Unit tests for the preprocessing pipeline and API (Issue #5)."""

from src.preprocess import build_preprocessor


def test_build_preprocessor_creates_transformer() -> None:
    """Basic smoke test verifying that ColumnTransformer is constructed properly."""
    preprocessor = build_preprocessor(
        numeric_features=["tenure", "MonthlyCharges", "TotalCharges"],
        categorical_features=["Contract", "InternetService"],
    )
    assert preprocessor is not None
    assert len(preprocessor.transformers) == 2
