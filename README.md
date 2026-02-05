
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

## Note
Binance UI currently enforces KYC even on Futures Testnet API creation.
Code uses official Futures Testnet endpoints and proper signing.
