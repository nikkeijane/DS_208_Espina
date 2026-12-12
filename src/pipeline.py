"""Reusable data preparation and validation for transaction spending analysis."""
import pandas as pd

COLUMNS = ['transactionDateTime', 'transactionAmount', 'merchantCategoryCode',
           'transactionType', 'cardPresent', 'isFraud']

def load_transactions(path):
    """Read only non-credential columns required for the analysis."""
    return pd.read_csv(path, usecols=COLUMNS)

def prepare_purchases(raw):
    """Keep valid purchases and derive calendar features without altering raw."""
    data = raw.copy()
    data['transactionDateTime'] = pd.to_datetime(data['transactionDateTime'], errors='coerce')
    df = data.loc[
        data['transactionType'].eq('PURCHASE') &
        data['transactionDateTime'].notna() &
        data['transactionAmount'].ge(0)
    ].copy()
    df['month'] = df['transactionDateTime'].dt.to_period('M').astype(str)
    df['weekday'] = df['transactionDateTime'].dt.day_name()
    df['is_weekend'] = df['transactionDateTime'].dt.dayofweek >= 5
    df['hour'] = df['transactionDateTime'].dt.hour
    return df

def category_summary(df):
    """Aggregate purchase amounts by merchant category."""
    return df.groupby('merchantCategoryCode').agg(
        purchases=('transactionAmount', 'size'),
        total_amount=('transactionAmount', 'sum'),
        mean_amount=('transactionAmount', 'mean'),
        median_amount=('transactionAmount', 'median')
    ).sort_values('total_amount', ascending=False)

def validate_purchases(df):
    """Raise AssertionError if purchase invariants are violated."""
    assert df['transactionType'].eq('PURCHASE').all()
    assert df['transactionAmount'].notna().all()
    assert df['transactionAmount'].ge(0).all()
    assert df['transactionDateTime'].notna().all()
    assert df['is_weekend'].dtype == bool
    return True
