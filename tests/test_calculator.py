import numpy as np
import pandas as pd
import pytest

from calculator import (
    calculate_max_drawdown,
    calculate_returns,
    calculate_rolling_volatility,
)
from config import TRADING_DAYS_PER_YEAR


def test_calculate_returns():
    data = pd.DataFrame({"Close": [100, 110]})
    returns = calculate_returns(data)
    assert returns["Returns"].iloc[0] == pytest.approx(0.10)


def test_calculate_rolling_volatility():
    no_returns_data = pd.DataFrame({"Close": [100, 110]})
    with pytest.raises(ValueError):
        calculate_rolling_volatility(no_returns_data)

    data = pd.DataFrame({"Returns": np.linspace(0.01, 0.02, 22)})
    rolling_vol = calculate_rolling_volatility(data)
    values = np.linspace(0.01, 0.02, 22)
    expected = np.std(values[1:], ddof=1) * np.sqrt(TRADING_DAYS_PER_YEAR)
    assert rolling_vol["Rolling Vol"].iloc[-1] == pytest.approx(expected)


def test_calculate_max_drawdown():
    t1_data = pd.DataFrame({"Close": [100, 110, 101]})
    assert calculate_max_drawdown(t1_data) is None

    t2_data = pd.DataFrame({"Close": [100, 110, 99]})
    assert calculate_max_drawdown(t2_data) == pytest.approx(-0.10)
