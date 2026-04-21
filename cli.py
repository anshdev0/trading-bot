import argparse
import sys

from bot.client import get_client, ping
from bot.validators import validate_order
from bot.orders import place_market_order, place_limit_order, place_stop_limit_order
from bot.logging_config import setup_logger

logger = setup_logger()


def print_summary(symbol, side, order_type, quantity, price=None, stop_price=None):
    print("\n--- Order Request ---")
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    if stop_price:
        print(f"  Stop Price : {stop_price}")
    print("---------------------\n")


def print_result(result):
    print("--- Order Response ---")
    print(f"  Order ID     : {result['orderId']}")
    print(f"  Status       : {result['status']}")
    print(f"  Executed Qty : {result['executedQty']}")
    print(f"  Avg Price    : {result['avgPrice']}")
    print("----------------------\n")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="Place orders on Binance Futures Testnet"
    )
    parser.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="BUY or SELL")
    parser.add_argument("--type", dest="order_type", required=True,
                        choices=["MARKET", "LIMIT", "STOP_LIMIT"], help="Order type")
    parser.add_argument("--qty", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Limit price (required for LIMIT and STOP_LIMIT)")
    parser.add_argument("--stop-price", required=False, dest="stop_price",
                        help="Stop trigger price (required for STOP_LIMIT)")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    # validate first, fail fast before touching the API
    try:
        symbol, side, order_type, quantity, price = validate_order(
            args.symbol, args.side, args.order_type, args.qty, args.price
        )
    except ValueError as e:
        print(f"\n[Validation Error]\n{e}\n")
        sys.exit(1)

    if order_type == "STOP_LIMIT":
        if not args.stop_price:
            print("\n[Validation Error]\n--stop-price is required for STOP_LIMIT orders\n")
            sys.exit(1)
        try:
            stop_price = float(args.stop_price)
        except ValueError:
            print(f"\n[Validation Error]\nInvalid stop price: '{args.stop_price}'\n")
            sys.exit(1)
    else:
        stop_price = None

    print_summary(symbol, side, order_type, quantity, price, stop_price)

    try:
        client = get_client()
    except ValueError as e:
        print(f"\n[Config Error] {e}\n")
        sys.exit(1)

    if not ping(client):
        print("\n[Error] Could not reach Binance Futures Testnet. Check your connection or API keys.\n")
        sys.exit(1)

    try:
        if order_type == "MARKET":
            result = place_market_order(client, symbol, side, quantity)
        elif order_type == "LIMIT":
            result = place_limit_order(client, symbol, side, quantity, price)
        elif order_type == "STOP_LIMIT":
            result = place_stop_limit_order(client, symbol, side, quantity, price, stop_price)

        print_result(result)
        print("✓ Order placed successfully\n")
        logger.info("Order flow completed successfully")

    except Exception as e:
        print(f"\n✗ Order failed: {e}\n")
        logger.error(f"Order flow failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()