# SP500-tracker

An interactive web application built on the Streamlit framework, designed for tracking and analyzing selected stock assets (SPY, IBM, MSFT). The application combines historical market data, technical indicators, and statistical modeling to predict future price movements.

## Main Features

*   **Market Data Tracking:** Fetching daily data via the Alpha Vantage API.
*   **Technical Analysis:** Automatic calculation of Simple Moving Averages (SMA 5, SMA 25, SMA 50) to monitor short-term and long-term trends.
*   **Seasonal Prediction:** Estimating the closing price at the end of the current month based on historical success rates and average monthly returns.
*   **Monte Carlo Simulation:** A stochastic model generating tens to hundreds of possible price scenarios through the end of the year. The model takes into account historical monthly volatility and the probability of growth/decline.
*   **Interactive UI:** The ability for users to dynamically change the number of generated scenarios in the Monte Carlo simulation.

## Technologies Used

*   **Python 3**
*   **Streamlit** (Frontend and interactive UI)
*   **Pandas & NumPy** (Data processing and vectorized mathematical operations)
*   **Alpha Vantage API** (Financial data source)

## Running the Project

1. Clone the repository.
2. Ensure you have the required libraries installed:
   `pip install streamlit pandas numpy requests`
3. Run the application in the terminal using the command:
   `streamlit run kalkulace.py`

*(Note: For the application to function correctly, you must set your own Alpha Vantage API key in the `api_test.py` file + you are limited with daily limit of requests.)*