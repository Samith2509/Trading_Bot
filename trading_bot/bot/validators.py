# bot/validators.py — Validates user input before any order is placed.
# All functions raise ValueError with clear messages on invalid input.
# No printing, no CLI logic, no side effects — purely validation.

from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str) -> str:
    """
    Ensure the trading symbol is a non-empty string.
    Strips whitespace and converts to uppercase.

    Args:
        symbol (str): Trading pair, e.g. "btcusdt".

    Returns:
        str: Cleaned and uppercased symbol, e.g. "BTCUSDT".

    Raises:
        ValueError: If symbol is empty or not a string.
    """
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValueError("Symbol must be a non-empty string (e.g. 'BTCUSDT').")
    return symbol.strip().upper()


def validate_side(side: str) -> str:
    """
    Ensure the order side is either 'BUY' or 'SELL' (case-insensitive).

    Args:
        side (str): Order direction, e.g. "buy" or "SELL".

    Returns:
        str: Uppercased side — "BUY" or "SELL".

    Raises:
        ValueError: If side is not "BUY" or "SELL".
    """
    if not isinstance(side, str):
        raise ValueError("Side must be a string ('BUY' or 'SELL').")

    normalised = side.strip().upper()

    if normalised not in VALID_SIDES:
        raise ValueError(
            f"Invalid side '{side}'. Must be one of: {', '.join(sorted(VALID_SIDES))}."
        )

    return normalised


def validate_order_type(order_type: str) -> str:
    """
    Ensure the order type is either 'MARKET' or 'LIMIT' (case-insensitive).

    Args:
        order_type (str): Order type, e.g. "market" or "LIMIT".

    Returns:
        str: Uppercased order type — "MARKET" or "LIMIT".

    Raises:
        ValueError: If order_type is not "MARKET" or "LIMIT".
    """
    if not isinstance(order_type, str):
        raise ValueError("Order type must be a string ('MARKET' or 'LIMIT').")

    normalised = order_type.strip().upper()

    if normalised not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Invalid order type '{order_type}'. "
            f"Must be one of: {', '.join(sorted(VALID_ORDER_TYPES))}."
        )

    return normalised


def validate_quantity(quantity: float) -> float:
    """
    Ensure the order quantity is a positive number.

    Args:
        quantity (float): Amount of the base asset to trade.

    Returns:
        float: The validated quantity.

    Raises:
        ValueError: If quantity is not a positive number.
    """
    if not isinstance(quantity, (int, float)):
        raise ValueError("Quantity must be a number.")

    if quantity <= 0:
        raise ValueError(
            f"Quantity must be greater than 0. Got: {quantity}."
        )

    return float(quantity)


def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    """
    Validate the price field based on the order type.

    - LIMIT orders: price must be a positive number.
    - MARKET orders: price is not required; returns None regardless of input.

    Args:
        price      (Optional[float]): The limit price, or None for market orders.
        order_type (str):          The validated order type ("MARKET" or "LIMIT").

    Returns:
        Optional[float]: Validated price for LIMIT orders, None for MARKET orders.

    Raises:
        ValueError: If order_type is LIMIT and price is missing or not positive.
    """
    normalised_type = order_type.strip().upper()

    if normalised_type == "MARKET":
        # Price is irrelevant for market orders — silently discard it.
        return None

    if normalised_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        if not isinstance(price, (int, float)):
            raise ValueError("Price must be a number.")
        if price <= 0:
            raise ValueError(
                f"Price must be greater than 0 for LIMIT orders. Got: {price}."
            )
        return float(price)

    # Fallback — order_type should already be validated before calling this.
    raise ValueError(
        f"Cannot validate price for unknown order type '{order_type}'."
    )

