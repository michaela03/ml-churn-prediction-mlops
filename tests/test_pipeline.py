"""Unit тестове за preprocessing pipeline-а и API-то (Issue #5)."""

from src.preprocess import build_preprocessor


def test_build_preprocessor_creates_transformer() -> None:
    """Базов smoke тест, че ColumnTransformer се конструира коректно."""
    preprocessor = build_preprocessor(
        numeric_features=["tenure", "MonthlyCharges", "TotalCharges"],
        categorical_features=["Contract", "InternetService"],
    )
    assert preprocessor is not None
    assert len(preprocessor.transformers) == 2
