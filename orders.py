from binance.exceptions import BinanceAPIException, BinanceOrderException
import logging


def place_market_order(client, symbol, side, quantity):
    try:
        logging.info(f"Placing MARKET order: {side} {quantity} {symbol}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"Order response: {order}")

        return order

    except BinanceAPIException as e:
        logging.error(f"Binance API error: {e}")
        raise

    except BinanceOrderException as e:
        logging.error(f"Order error: {e}")
        raise

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        raise

def place_limit_order(client, symbol, side, quantity, price):
    try:
        logging.info(f"Placing LIMIT order: {side} {quantity} {symbol} at {price}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logging.info(f"Order response: {order}")

        return order

    except BinanceAPIException as e:
        logging.error(f"Binance API error: {e}")
        raise

    except BinanceOrderException as e:
        logging.error(f"Order error: {e}")
        raise

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        raise