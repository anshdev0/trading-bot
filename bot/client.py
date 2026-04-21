import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()


def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise ValueError("API credentials missing. Check your .env file.")

    client = Client(api_key, api_secret, testnet=True)
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    logger.debug("Binance Futures testnet client initialized")
    return client


def ping(client):
    try:
        client.futures_ping()
        logger.info("Binance Futures testnet is reachable")
        return True
    except BinanceAPIException as e:
        logger.error(f"Ping failed: {e}")
        return False