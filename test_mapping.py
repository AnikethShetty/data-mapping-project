import unittest
import pandas as pd
import os

LOOKUP_COLUMN = "lookup_key"


class TestDataMapping(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.raw_df = pd.read_csv("raw_data.csv")
        cls.reference_df = pd.read_excel("reference_data.xlsx")
        cls.output_df = pd.read_csv("mapped_output.csv")

    # Test 1: Output file exists
    def test_output_file_exists(self):
        self.assertTrue(os.path.exists("mapped_output.csv"))

    # Test 2: No duplicate lookup values in output
    def test_no_duplicates_in_output(self):
        duplicates = self.output_df[LOOKUP_COLUMN].duplicated().sum()
        self.assertEqual(duplicates, 0)

    # Test 3: Output contains only matching records
    def test_output_contains_only_matching_values(self):
        raw_values = set(self.raw_df[LOOKUP_COLUMN])
        output_values = set(self.output_df[LOOKUP_COLUMN])
        self.assertTrue(output_values.issubset(raw_values))

    # Test 4: Output contains all reference columns
    def test_all_columns_present(self):
        self.assertEqual(
            set(self.output_df.columns),
            set(self.reference_df.columns)
        )

    # Test 5: Row count matches unique matches
    def test_row_count_matches(self):
        unique_raw_values = set(self.raw_df[LOOKUP_COLUMN])
        expected_matches = self.reference_df[
            self.reference_df[LOOKUP_COLUMN].isin(unique_raw_values)
        ]
        self.assertEqual(len(self.output_df), len(expected_matches))


if __name__ == "__main__":
    unittest.main()