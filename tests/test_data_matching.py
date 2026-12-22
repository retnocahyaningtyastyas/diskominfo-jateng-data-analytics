
import sys
import unittest
from pathlib import Path

import pandas as pd


# Project root
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.data_matching import (
    detect_key_candidates,
    match_datasets,
)


class TestDataMatching(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Load sample datasets once."""

        cls.df1 = pd.read_csv(
            ROOT / "data/samples/customer_profiles.csv"
        )

        cls.df2 = pd.read_csv(
            ROOT / "data/samples/customer_transactions.csv"
        )

    def test_01_detect_key_candidates(self):
        """Detect a valid shared matching key."""

        candidates = detect_key_candidates(
            self.df1,
            self.df2
        )

        self.assertIn("customer_id", candidates)

    def test_02_customer_dataset_matching(self):
        """Match customer profiles and transactions."""

        matched, diagnostics = match_datasets(
            df1=self.df1,
            df2=self.df2,
            key1="customer_id",
            key2="customer_id",
            column_x="age",
            column_y="total_spend_idr",
            aggregation_x=None,
            aggregation_y="sum"
        )

        self.assertEqual(len(matched), 100)
        self.assertEqual(diagnostics["matched_rows"], 100)
        self.assertEqual(diagnostics["unmatched_data1"], 0)
        self.assertEqual(diagnostics["unmatched_data2"], 0)

    def test_03_different_row_order(self):
        """Match records by key instead of row position."""

        df1 = pd.DataFrame({
            "region_id": ["A", "B", "C"],
            "population": [1000, 2000, 3000]
        })

        df2 = pd.DataFrame({
            "region_id": ["C", "A", "B"],
            "cases": [30, 10, 20]
        })

        candidates = detect_key_candidates(df1, df2)

        self.assertIn("region_id", candidates)

        matched, _ = match_datasets(
            df1=df1,
            df2=df2,
            key1="region_id",
            key2="region_id",
            column_x="population",
            column_y="cases"
        )

        self.assertEqual(len(matched), 3)

        result = matched.set_index("_key")

        self.assertEqual(result.loc["A", "x"], 1000)
        self.assertEqual(result.loc["A", "y"], 10)

        self.assertEqual(result.loc["B", "x"], 2000)
        self.assertEqual(result.loc["B", "y"], 20)

        self.assertEqual(result.loc["C", "x"], 3000)
        self.assertEqual(result.loc["C", "y"], 30)

    def test_04_no_shared_key(self):
        """Reject datasets without a shared key."""

        df1 = pd.DataFrame({
            "population": [1000, 2000, 3000],
            "income": [500, 700, 900]
        })

        df2 = pd.DataFrame({
            "cases": [10, 20, 30],
            "expenses": [100, 200, 300]
        })

        candidates = detect_key_candidates(df1, df2)

        self.assertEqual(candidates, [])

    def test_05_non_overlapping_keys(self):
        """Reject shared column names without matching values."""

        df1 = pd.DataFrame({
            "region_id": ["A", "B", "C"],
            "population": [1000, 2000, 3000]
        })

        df2 = pd.DataFrame({
            "region_id": ["X", "Y", "Z"],
            "cases": [10, 20, 30]
        })

        candidates = detect_key_candidates(df1, df2)

        self.assertEqual(candidates, [])

    def test_06_infinite_values(self):
        """Exclude infinite numeric values."""

        df1 = pd.DataFrame({
            "region_id": ["A", "B", "C"],
            "value": [1.0, float("inf"), 3.0]
        })

        df2 = pd.DataFrame({
            "region_id": ["A", "B", "C"],
            "value": [4.0, 5.0, 6.0]
        })

        matched, diagnostics = match_datasets(
            df1,
            df2,
            "region_id",
            "region_id",
            "value",
            "value"
        )

        self.assertEqual(len(matched), 2)
        self.assertEqual(diagnostics["valid_rows_data1"], 2)
        self.assertNotIn("B", matched["_key"].tolist())

    def test_07_preserve_original_data(self):
        """Ensure matching does not modify source datasets."""

        df1 = pd.DataFrame({
            "region_id": ["A", "B", "C"],
            "value": [1.0, float("inf"), 3.0]
        })

        df2 = pd.DataFrame({
            "region_id": ["A", "B", "C"],
            "value": [4.0, 5.0, 6.0]
        })

        original_df1 = df1.copy(deep=True)
        original_df2 = df2.copy(deep=True)

        match_datasets(
            df1,
            df2,
            "region_id",
            "region_id",
            "value",
            "value"
        )

        pd.testing.assert_frame_equal(df1, original_df1)
        pd.testing.assert_frame_equal(df2, original_df2)

    def test_08_manual_matching(self):
        """Match datasets using different key column names."""

        df1 = pd.DataFrame({
            "customer_id": ["A", "B", "C"],
            "age": [21, 30, 40]
        })

        df2 = pd.DataFrame({
            "client_id": ["C", "A", "B"],
            "spending": [300, 100, 200]
        })

        matched, _ = match_datasets(
            df1=df1,
            df2=df2,
            key1="customer_id",
            key2="client_id",
            column_x="age",
            column_y="spending"
        )

        self.assertEqual(len(matched), 3)

        result = matched.set_index("_key")

        self.assertEqual(result.loc["A", "y"], 100)
        self.assertEqual(result.loc["B", "y"], 200)
        self.assertEqual(result.loc["C", "y"], 300)

    def test_09_sum_aggregation(self):
        """Aggregate duplicate keys using SUM."""

        df1 = pd.DataFrame({
            "customer_id": ["A", "B", "C"],
            "age": [20, 30, 40]
        })

        df2 = pd.DataFrame({
            "customer_id": ["A", "A", "B", "B", "C"],
            "spending": [100, 200, 300, 400, 500]
        })

        matched, _ = match_datasets(
            df1=df1,
            df2=df2,
            key1="customer_id",
            key2="customer_id",
            column_x="age",
            column_y="spending",
            aggregation_x=None,
            aggregation_y="sum"
        )

        self.assertEqual(len(matched), 3)

        result = matched.set_index("_key")

        self.assertEqual(result.loc["A", "y"], 300)
        self.assertEqual(result.loc["B", "y"], 700)
        self.assertEqual(result.loc["C", "y"], 500)

    def test_10_mean_aggregation(self):
        """Aggregate duplicate keys using MEAN."""

        df1 = pd.DataFrame({
            "customer_id": ["A", "B", "C"],
            "age": [20, 30, 40]
        })

        df2 = pd.DataFrame({
            "customer_id": ["A", "A", "B", "B", "C"],
            "spending": [100, 200, 300, 400, 500]
        })

        matched, _ = match_datasets(
            df1=df1,
            df2=df2,
            key1="customer_id",
            key2="customer_id",
            column_x="age",
            column_y="spending",
            aggregation_x=None,
            aggregation_y="mean"
        )

        self.assertEqual(len(matched), 3)

        result = matched.set_index("_key")

        self.assertAlmostEqual(result.loc["A", "y"], 150)
        self.assertAlmostEqual(result.loc["B", "y"], 350)
        self.assertAlmostEqual(result.loc["C", "y"], 500)

    def test_11_partial_matching(self):
        """Report matched and unmatched keys correctly."""

        df1 = pd.DataFrame({
            "region_id": ["A", "B", "C", "D"],
            "population": [1000, 2000, 3000, 4000]
        })

        df2 = pd.DataFrame({
            "region_id": ["A", "B", "C", "E"],
            "cases": [10, 20, 30, 50]
        })

        matched, diagnostics = match_datasets(
            df1=df1,
            df2=df2,
            key1="region_id",
            key2="region_id",
            column_x="population",
            column_y="cases"
        )

        self.assertEqual(len(matched), 3)
        self.assertEqual(diagnostics["matched_rows"], 3)
        self.assertEqual(diagnostics["unmatched_data1"], 1)
        self.assertEqual(diagnostics["unmatched_data2"], 1)

        self.assertEqual(
            set(matched["_key"]),
            {"A", "B", "C"}
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
