# bot/client.py — Handles Binance Futures API client initialization and connection.
# Loads credentials from environment variables (.env) and wraps Futures Testnet communication.

import logging
import os

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

from bot.logging_config import setup_logging

# Futures Testnet base URLs required by python-binance
FUTURES_TESTNET_URL = "https://testnet.binancefuture.com"

logger = logging.getLogger(__name__)


class BinanceClient:
    """
    Thin wrapper around the python-binance Client configured
    for the Binance Futures Testnet.

    Usage:
        client = BinanceClient()
        response = client.place_order({...})
    """

    def __init__(self) -> None:
        """
        Load API credentials from the .env file, initialise the Binance
        client, and point it at the Futures Testnet endpoints.

        Raises:
            EnvironmentError: If API_KEY or API_SECRET are missing from the environment.
        """
        setup_logging()

        load_dotenv()

        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            raise EnvironmentError(
                "API_KEY and API_SECRET must be set in a .env file in the project root."
            )

        # Initialise the client and override the base URLs for Futures Testnet.
        self.client = Client(api_key, api_secret, testnet=True)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

        logger.info("BinanceClient initialised — connected to Futures Testnet.")

    def place_order(self, params: dict) -> dict:
        """
        Place a Futures order on the Binance Testnet.

        Args:
            params (dict): Order parameters, e.g.:
                {
                    "symbol":   "BTCUSDT",
                    "side":     "BUY",       # BUY | SELL
                    "type":     "MARKET",    # MARKET | LIMIT
                    "quantity": 0.001,
                    # For LIMIT orders, also include:
                    # "price":        50000,
                    # "timeInForce":  "GTC",
                }

        Returns:
            dict: Raw API response from Binance on success.
            dict: {"error": "<message>"} on failure.
        """
        logger.info("Placing order with params: %s", params)

        try:
            response = self.client.futures_create_order(**params)
            logger.info("Order placed successfully. Response: %s", response)
            return response

        except BinanceAPIException as exc:
            logger.error(
                "Binance API error [code=%s]: %s", exc.status_code, exc.message
            )
            return {"error": f"Binance API error {exc.status_code}: {exc.message}"}

        except BinanceRequestException as exc:
            logger.error("Binance request error: %s", exc.message)
            return {"error": f"Binance request error: {exc.message}"}

        except Exception as exc:  # pylint: disable=broad-except
            logger.exception("Unexpected error while placing order: %s", exc)
            return {"error": f"Unexpected error: {exc}"}

