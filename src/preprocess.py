"""Data Preprocessing Pipeline (без Data Leakage).

Issue #2:
- Почистване на данните (напр. конвертиране на `TotalCharges` в числов тип).
- Стратифицирано разделяне на Train / Validation / Test преди fit на трансформациите.
- `ColumnTransformer` + `Pipeline` (`SimpleImputer`, `StandardScaler`, `OneHotEncoder`).
"""

from pathlib import Path
from typing import Tuple

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def load_data(filepath: str | Path) -> pd.DataFrame:
    """Зарежда суровия dataset от CSV файл."""
    raise NotImplementedError("TODO (Issue #2): Имплементирай зареждането и базовото почистване.")


def split_data(
    df: pd.DataFrame,
    target_col: str = "Churn",
    test_size: float = 0.2,
    val_size: float = 0.2,
    random_state: int = 42,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.Series, pd.Series, pd.Series]:
    """Разделя данните на Train, Validation и Test със стратификация (stratify=y)."""
    raise NotImplementedError("TODO (Issue #2): Имплементирай стратифицирано разделяне без Data Leakage.")


def build_preprocessor(
    numeric_features: list[str],
    categorical_features: list[str],
) -> ColumnTransformer:
    """Създава scikit-learn ColumnTransformer за числови и категорийни признаци."""
    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numeric_features),
            ("cat", categorical_pipeline, categorical_features),
        ]
    )
