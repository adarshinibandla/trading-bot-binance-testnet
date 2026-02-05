
from .client import BinanceClient

def create_order(symbol, side, order_type, quantity, price=None):
    client = BinanceClient()
    data = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }
    if order_type == "LIMIT":
        data["price"] = price
        data["timeInForce"] = "GTC"
    return client.place_order(data)
