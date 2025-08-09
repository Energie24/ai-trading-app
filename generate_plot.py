import pandas as pd
import os

def test_csv_reading():
    """Reads stock data from a CSV."""
    csv_path = 'mock_stock_data.csv'
    print(f"Reading CSV from {csv_path}")
    df = pd.read_csv(csv_path)
    print("CSV read successfully.")
    print(df.head())

if __name__ == '__main__':
    test_csv_reading()
