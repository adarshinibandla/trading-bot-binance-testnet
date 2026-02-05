
def validate_args(args):
    if args.side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")
    if args.order_type not in ("MARKET", "LIMIT"):
        raise ValueError("Order type must be MARKET or LIMIT")
    if args.order_type == "LIMIT" and args.price is None:
        raise ValueError("Price is required for LIMIT orders")
