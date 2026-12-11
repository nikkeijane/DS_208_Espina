"""Tests use tiny fixtures; they do not require reading the large CSV."""
import unittest
import pandas as pd
from src.pipeline import prepare_purchases, category_summary, validate_purchases

class TestPipeline(unittest.TestCase):
    def setUp(self):
        self.raw = pd.DataFrame({
            'transactionDateTime': ['2016-01-02 12:00', '2016-01-04 12:00', 'bad', '2016-01-05 08:00'],
            'transactionAmount': [20.0, 30.0, 50.0, -5.0],
            'merchantCategoryCode': ['food', 'food', 'fuel', 'fuel'],
            'transactionType': ['PURCHASE', 'PURCHASE', 'REVERSAL', 'PURCHASE'],
            'cardPresent': [1, 1, 0, 0],
            'isFraud': [0, 0, 0, 0],
        })
    def test_filter_and_preserve_original(self):
        df = prepare_purchases(self.raw)
        self.assertEqual(len(df), 2)
        self.assertEqual(self.raw['transactionDateTime'].iloc[0], '2016-01-02 12:00')
    def test_weekend(self):
        df = prepare_purchases(self.raw)
        self.assertEqual(df['is_weekend'].tolist(), [True, False])
    def test_group_totals(self):
        df = prepare_purchases(self.raw)
        s = category_summary(df)
        self.assertEqual(s.loc['food', 'total_amount'], 50.0)
        self.assertEqual(s['purchases'].sum(), len(df))
    def test_validation(self):
        self.assertTrue(validate_purchases(prepare_purchases(self.raw)))
    def test_invalid_data_fails(self):
        df = prepare_purchases(self.raw)
        df.loc[df.index[0], 'transactionAmount'] = -1
        with self.assertRaises(AssertionError): validate_purchases(df)

if __name__ == '__main__':
    unittest.main()
