from datetime import datetime
from typing import Optional

import pandas as pd
import yfinance as yf

from config import DEFAULT_PERIOD, RAW_DATA_PATH


def fetch_data(ticker, period=DEFAULT_PERIOD) -> Optional[pd.DataFrame]:
    try:
        data = yf.download(ticker, period=period)
        if data is None or data.empty:
            raise ValueError(f"No data found for {ticker}.")

        data.columns = data.columns.droplevel(1)
        closing_prices = data[["Close"]]
        closing_prices.to_csv(
            f"{RAW_DATA_PATH}{ticker}_{period}_close_{datetime.today().strftime('%Y-%m-%d')}.csv"
        )
        return closing_prices

    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return None
