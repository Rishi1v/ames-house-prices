"""Train a log-price ridge model and export it for the browser."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SOURCE = "https://raw.githubusercontent.com/hiftekhar/ames-dataset/6633152e0dd914e44c725469d1594ebaead20050/AmesHousing.csv"
FEATURES = ["Gr Liv Area", "Lot Area", "Year Built", "Overall Qual", "Garage Cars", "Total Bsmt SF"]


def fit(train):
    x = train[FEATURES].astype(float)
    fill = x.median()
    x = x.fillna(fill)
    center, scale = x.mean(), x.std()
    z = ((x - center) / scale).to_numpy()
    y = np.log(train.SalePrice.to_numpy())
    # Penalize slopes only. Centering lets us fit the intercept separately.
    slopes = np.linalg.solve(z.T @ z + 10 * np.eye(len(FEATURES)), z.T @ (y - y.mean()))
    weights = slopes / scale.to_numpy()
    return dict(features=FEATURES, fill=fill.tolist(), weights=weights.tolist(),
                bias=float(y.mean() - center.to_numpy() @ weights))


def predict(model, data):
    x = data[FEATURES].fillna(dict(zip(FEATURES, model["fill"])))
    return np.exp(model["bias"] + x.to_numpy() @ model["weights"])


def evaluate(df):
    train = df[df["Yr Sold"] < 2010]
    test = df[df["Yr Sold"] == 2010]
    if train.empty or test.empty:
        raise ValueError("Expected both pre-2010 and 2010 sales")
    model = fit(train)
    actual = test.SalePrice.to_numpy()
    errors = np.abs(actual - predict(model, test))
    baseline = np.abs(actual - train.SalePrice.median())
    model.update(train=len(train), test=len(test), mae=round(errors.mean()),
                 baseline=round(baseline.mean()), median_error=round(np.median(errors)))
    return model


if __name__ == "__main__":
    sales = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else SOURCE)
    result = evaluate(sales)
    payload = json.dumps(result, indent=2, allow_nan=False)
    Path(__file__).with_name("model.js").write_text("const model = " + payload + ";\n", encoding="utf-8")
    print(payload)
