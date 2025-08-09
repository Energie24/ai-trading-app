from app import app
from flask import render_template, request
import csv

def get_signals(asset_type='stock'):
    """
    Calculates moving averages and generates buy/sell signals with a confidence score.
    """
    filename = 'mock_stock_data.csv'
    if asset_type == 'crypto':
        filename = 'mock_crypto_data.csv'

    signals = []
    try:
        with open(filename, 'r') as f:
            reader = csv.reader(f)
            header = next(reader)  # Skip header
            data = list(reader)

        close_prices = [float(row[4]) for row in data]

        short_window = 2
        long_window = 5

        if len(close_prices) >= long_window:
            for i in range(long_window - 1, len(close_prices)):
                short_sma = sum(close_prices[i - short_window + 1:i + 1]) / short_window
                long_sma = sum(close_prices[i - long_window + 1:i + 1]) / long_window

                if i > long_window - 1:
                    prev_short_sma = sum(close_prices[i - short_window:i]) / short_window
                    prev_long_sma = sum(close_prices[i - long_window:i]) / long_window

                    if short_sma > long_sma and prev_short_sma <= prev_long_sma:
                        diff = (short_sma - long_sma) / long_sma
                        confidence = min(int((diff * 100) * 20), 100)
                        signals.append(('Buy', confidence))
                    elif short_sma < long_sma and prev_short_sma >= prev_long_sma:
                        diff = (long_sma - short_sma) / short_sma
                        confidence = min(int((diff * 100) * 20), 100)
                        signals.append(('Sell', confidence))
                    else:
                        signals.append(('Hold', 0))
                else:
                    signals.append(('Hold', 0)) # Not enough data for crossover signal yet

    except FileNotFoundError:
        print(f"{filename} not found.")
        return [("N/A", 0)]
    except Exception as e:
        print(f"An error occurred: {e}")
        return ["Error"]

    return signals

@app.route('/', methods=['GET', 'POST'])
@app.route('/index', methods=['GET', 'POST'])
def index():
    ticker = None
    asset_type = 'stock' # Default
    if request.method == 'POST':
        ticker = request.form['ticker']
        asset_type = request.form.get('asset_type', 'stock')

    signals = get_signals(asset_type)
    latest_signal, latest_confidence = signals[-1] if signals else ("N/A", 0)
    return render_template('index.html',
                           title='Home',
                           stock_image='static/images/stock_plot.png',
                           signal=latest_signal,
                           confidence=latest_confidence,
                           ticker=ticker,
                           asset_type=asset_type)
