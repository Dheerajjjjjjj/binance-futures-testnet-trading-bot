import argparse
import logging

from client import get_client
from orders import place_market_order, place_limit_order


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    client = get_client()

    logging.info("CLI arguments received")
    logging.info(args)

    if args.type == "MARKET":
        response = place_market_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            quantity=args.quantity
        )

    elif args.type == "LIMIT":
        if args.price is None:
            raise ValueError("Price is required for LIMIT orders")

        response = place_limit_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            quantity=args.quantity,
            price=args.price
        )

    print("\nOrder Request Summary")
    print("---------------------")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.type == "LIMIT":
        print(f"Price: {args.price}")

    print("\nOrder Response")
    print("--------------")
    print(f"Order ID: {response.get('orderId')}")
    print(f"Status: {response.get('status')}")
    print(f"Executed Qty: {response.get('executedQty')}")
    print(f"Average Price: {response.get('avgPrice')}")


if __name__ == "__main__":
    main()