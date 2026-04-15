# bot/orders.py — Contains order placement logic for market and limit orders.
# Delegates all API communication to BinanceClient from client.py.

import logging

from bot.client import BinanceClient

logger = logging.getLogger(__name__)

# Single shared client instance used by all order functions in this module.
_client = BinanceClient()


def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    """
    Place a MARKET order on Binance Futures Testnet.

    A market order executes immediately at the best available price.
    Supports both BUY and SELL sides.

    Args:
        symbol   (str):   Trading pair, e.g. "BTCUSDT".
        side     (str):   Order direction — "BUY" or "SELL".
        quantity (float): Amount of the base asset to trade.

    Returns:
        dict: Binance API response on success, or {"error": "..."} on failure.
    """
    params = {
        "symbol":   symbol,
        "side":     side,
        "type":     "MARKET",
        "quantity": quantity,
    }

    logger.info(
        "Submitting MARKET order — symbol=%s, side=%s, quantity=%s",
        symbol, side, quantity,
    )

    return _client.place_order(params)


def place_limit_order(
    symbol: str,
    side: str,
    quantity: float,
    price: float,
) -> dict:
    """
    Place a LIMIT order on Binance Futures Testnet.

    A limit order executes only when the market reaches the specified price.
    Uses timeInForce=GTC (Good Till Cancelled) by default.
    Supports both BUY and SELL sides.

    Args:
        symbol   (str):   Trading pair, e.g. "BTCUSDT".
        side     (str):   Order direction — "BUY" or "SELL".
        quantity (float): Amount of the base asset to trade.
        price    (float): Limit price at which the order should execute.

    Returns:
        dict: Binance API response on success, or {"error": "..."} on failure.
    """
    params = {
        "symbol":      symbol,
        "side":        side,
        "type":        "LIMIT",
        "quantity":    quantity,
        "price":       price,
        "timeInForce": "GTC",
    }

    logger.info(
        "Submitting LIMIT order — symbol=%s, side=%s, quantity=%s, price=%s",
        symbol, side, quantity, price,
    )

    return _client.place_order(params)

