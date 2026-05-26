from typing import Optional

import numpy as np
import pandas as pd

from config import DRAWDOWN_THRESHOLD, ROLLING_WINDOW, TRADING_DAYS_PER_YEAR


def calculate_returns(data: pd.DataFrame) -> pd.DataFrame:
    data["Returns"] = data["Close"].pct_change()
    return data.dropna()


def calculate_rolling_volatility(data: pd.DataFrame) -> pd.DataFrame:
    if "Returns" not in data.columns:
        raise ValueError("Returns column is missing. Please calculate returns first.")

    data["Rolling Vol"] = data["Returns"].rolling(
        window=ROLLING_WINDOW
    ).std() * np.sqrt(TRADING_DAYS_PER_YEAR)
    return data


def calculate_max_drawdown(data: pd.DataFrame) -> Optional[float]:
    drawdown = (data["Close"] - data["Close"].cummax()) / data["Close"].cummax()
    significant = drawdown[drawdown <= -DRAWDOWN_THRESHOLD]

    if significant.empty:
        return None

    return float(significant.min())
