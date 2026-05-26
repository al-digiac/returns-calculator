import sys
from datetime import datetime

from calculator import (
    calculate_max_drawdown,
    calculate_returns,
    calculate_rolling_volatility,
)
from config import DRAWDOWN_THRESHOLD, OUTPUT_DATA_PATH
from fetcher import fetch_data

if len(sys.argv) < 2:
    print("Please provide a ticker symbol. Usage: python main.py AAPL")
    sys.exit(1)

ticker = sys.argv[1]

data = fetch_data(ticker)

if data is not None:
    print(data.columns)
    print(data.head())
    data = calculate_returns(data)
    data = calculate_rolling_volatility(data)
    max_drawdown = calculate_max_drawdown(data)

    if max_drawdown is not None:
        print(f"Max Drawdown for {ticker}: {max_drawdown:.2%}")

    else:
        print(
            f"No significant drawdown (>{DRAWDOWN_THRESHOLD:.2%}) found for {ticker}."
        )

    data.round(4).to_csv(
        f"{OUTPUT_DATA_PATH}{ticker}_processed_{datetime.today().strftime('%Y-%m-%d')}.csv"
    )
