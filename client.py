from logging_config import setup_logger
import logging
import os
from dotenv import load_dotenv
from binance.client import Client


def get_client():
    setup_logger()
    logging.info("Initializing Binance Futures Testnet client")

    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY")
    secret_key = os.getenv("BINANCE_SECRET_KEY")

    if not api_key or not secret_key:
        raise ValueError("API Key or Secret Key not found in .env file")

    client = Client(api_key, secret_key, testnet=True)

    return client