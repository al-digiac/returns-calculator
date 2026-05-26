# returns-calculator

A command-line tool that fetches closing price data for a ticker from yfinance, calculates returns over a specified period, rolling volatility over a specified window, and prints the maximum drawdown to the terminal.

## Setup

1. Ensure Python is installed on your machine.

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create the data directories:
```bash
mkdir -p data/raw data/outputs
```

5. Optionally adjust configuration values in `config.py`. Note that `DEFAULT_PERIOD` must be a valid yfinance period string (e.g. `1d`, `1mo`, `1y`).

## Usage

Run the tool from the project root, passing a valid ticker symbol as a command-line argument:

```bash
python main.py AAPL
```

Results are written to `./data/outputs/` and the maximum drawdown is printed to the terminal.

## Output

**Raw data** (`./data/raw/`) contains closing price data only, straight from yfinance.

**Processed data** (`./data/outputs/`) contains three columns:

- `Returns` — the percent change from yesterday's closing price to today's closing price, expressed as a decimal. Represents the daily gain or loss on the stock price.
- `Rolling Vol` — rolling annualized volatility over a 21-trading-day window. Measures how quickly and significantly the stock price fluctuates. A higher value indicates greater risk and uncertainty.
- `Max Drawdown` — printed to the terminal. Represents the largest percentage drop from the stock's peak price to its trough over the selected period.