"""Offline checks. Run python -m unittest from the project folder."""
import unittest

import numpy as np
import pandas as pd

from train import FEATURES, evaluate, fit, predict


class HousingTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(22)
        self.df = pd.DataFrame(rng.normal(size=(20, 6)), columns=FEATURES)
        self.df["Yr Sold"] = [2009] * 16 + [2010] * 4
        self.df["SalePrice"] = np.arange(20) * 5000 + 100000

    def test_holdout_does_not_affect_training(self):
        first = evaluate(self.df)
        self.df.loc[16:, FEATURES] = 999
        self.df.loc[16:, "SalePrice"] = 1
        second = evaluate(self.df)
        for key in ("weights", "bias", "fill"):
            self.assertEqual(first[key], second[key])
        self.assertEqual((first["train"], first["test"]), (16, 4))

    def test_missing_values_use_training_medians(self):
        model = fit(self.df)
        empty = pd.DataFrame([[np.nan] * 6], columns=FEATURES)
        filled = pd.DataFrame([model["fill"]], columns=FEATURES)
        np.testing.assert_allclose(predict(model, empty), predict(model, filled))

    def test_constant_price(self):
        self.df["SalePrice"] = 100000
        self.assertEqual(evaluate(self.df)["mae"], 0)
