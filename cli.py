
import argparse, logging
from bot.orders import create_order
from bot.validators import validate_args
from bot.logging_config import setup_logging

setup_logging()

parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--order-type", required=True, dest="order_type")
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    validate_args(args)
    logging.info(f"Placing order: {vars(args)}")
    response = create_order(args.symbol, args.side, args.order_type, args.quantity, args.price)
    print("Order Response:", response)
    logging.info(f"Order response: {response}")
except Exception as e:
    logging.error(str(e))
    print("Error:", e)
