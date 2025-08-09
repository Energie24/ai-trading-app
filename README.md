# AI Stock and Crypto Analyzer

This project is a web-based application that analyzes market data to generate simple "Buy" or "Sell" signals. It is designed to be a prototype demonstrating the core concepts of an AI-powered trading signal generator.

## Features

-   **Stock and Crypto Analysis:** Generates signals for both stocks and cryptocurrencies.
-   **Simple AI Strategy:** Uses a Simple Moving Average (SMA) crossover strategy to generate signals.
-   **Confidence Score:** Provides a confidence score (0-100%) for each "Buy" or "Sell" signal.
-   **User-Friendly UI:** A simple interface to select an asset type and enter a ticker.
-   **Dark/Light Mode:** A theme toggle for user comfort.

## Important Note on Data Source

This prototype was developed in a sandboxed environment with **no access to the public internet**. Because of this, it was not possible to connect to live financial data APIs like Yahoo Finance, Alpha Vantage, or Binance.

To allow for the development and demonstration of the application's features, the application uses **static mock data** stored in `mock_stock_data.csv` and `mock_crypto_data.csv`.

**Therefore, the application does not display real-time data or signals.** The analysis is performed on the hardcoded data. To connect this application to a live data source, you would need to modify the `get_signals` function in `app/routes.py` to fetch data from your chosen API.

## How to Run

1.  **Clone the repository** (or ensure you have all the project files).
2.  **Install dependencies:** It is recommended to use a virtual environment.
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
3.  **Run the application:**
    ```bash
    python3 run.py
    ```
4.  **View the application:** Open your web browser and navigate to `http://127.0.0.1:5000`.

## How to Test

Currently, the project does not have an automated test suite. You can test the application manually:

-   Navigate to the home page and observe the default view.
-   Use the theme toggle button to switch between light and dark modes.
-   Select "Stock" or "Crypto" from the dropdown.
-   Enter a ticker symbol (e.g., "AAPL" or "BTC") and click "Analyze".
-   Observe that the UI updates to show the signal and confidence score based on the selected mock data.

## How to Expand

This prototype provides a solid foundation that can be expanded in many ways:

-   **Connect to a Live API:** The most important next step is to replace the mock data logic in `app/routes.py` with calls to a real financial data API.
-   **More Advanced AI Models:** The simple SMA strategy could be replaced or augmented with more sophisticated models, such as:
    -   Other technical indicators (RSI, MACD).
    -   Machine learning models (e.g., LSTM networks) trained on historical data.
    -   Sentiment analysis from news headlines.
-   **Real-time Updates & Notifications:** Implement WebSockets for real-time chart and signal updates. Add email or push notifications for new signals.
-   **User Accounts:** Add user registration and login to allow users to save their favorite assets and track a portfolio.
-   **Robust Testing:** Add a full suite of unit and integration tests.
