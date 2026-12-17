"""Trains the model and saves it to model.joblib. Run: python train.py"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from fields import CHOICES, COLUMNS, NUMBERS

HERE = Path(__file__).parent
METRICS = {"accuracy": "accuracy", "ROC AUC": "roc_auc"}


def load_data():
    data = pd.read_csv(HERE / "data" / "job_placement.csv", encoding="utf-8-sig")
    return data[COLUMNS], (data["status"] == "Placed").astype(int)


def build_model():
    prepare = ColumnTransformer([
        ("numbers", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMBERS),
        ("choices", make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")), CHOICES),
    ])
    estimator = LogisticRegression(alpha=2, max_iter=1000)
    return Pipeline([("prepare", prepare), ("model", estimator)])


def main():
    x, y = load_data()
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_validate(build_model(), x, y, cv=folds, scoring=METRICS)
    for name in METRICS:
        print(f"{name}: {abs(scores[f'test_{name}'].mean()):.3f}")
    joblib.dump(build_model().fit(x, y), HERE / "model.joblib", compress=3)


if __name__ == "__main__":
    main()
