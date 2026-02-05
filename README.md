
# Binance Futures Testnet Trading Bot

## Setup
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Environment Variables
```bash
export BINANCE_API_KEY="your_testnet_key"
export BINANCE_SECRET_KEY="your_testnet_secret"
```

## Run
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 70000
```

## Note on Binance Futures Testnet API

Binance currently enforces Intermediate Identity Verification even for the Testnet UI.
Because of this, testnet order placement sometimes returns HTTP 401 Unauthorized errors.
Logs capture both request attempts and resulting errors, demonstrating logging
and error-handling implementation.

