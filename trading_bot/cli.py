import argparse
import sys
import logging

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import setup_logging

logger = logging.getLogger(__name__)


def main():
    setup_logging()
    parser = argparse.ArgumentParser(description="Trading Bot CLI - Place market and limit orders.")
    parser.add_argument("--symbol", type=str, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, help="Order side: BUY or SELL")
    parser.add_argument("--type", type=str, help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, help="Quantity to trade")
    parser.add_argument("--price", type=float, help="Limit price (required only for LIMIT orders)")

    args = parser.parse_args()

    try:
        # Interactive Prompts for missing arguments
        if not args.symbol:
            args.symbol = input("Enter symbol (e.g., BTCUSDT): ").strip()
        if not args.side:
            args.side = input("Enter side (BUY / SELL): ").strip()
        if not args.type:
            args.type = input("Enter order type (MARKET / LIMIT): ").strip()

        # Validate early inputs
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)

        raw_quantity = args.quantity
        if raw_quantity is None:
            while True:
                try:
                    q_str = input("Enter quantity to trade: ").strip()
                    raw_quantity = float(q_str)
                    break
                except ValueError:
                    print("  -> Invalid input. Please enter a valid number for quantity.")
        quantity = validate_quantity(raw_quantity)

        raw_price = args.price
        if order_type == "LIMIT" and raw_price is None:
            while True:
                try:
                    p_str = input("Enter limit price: ").strip()
                    raw_price = float(p_str)
                    break
                except ValueError:
                    print("  -> Invalid input. Please enter a valid number for price.")
        
        price = validate_price(raw_price, order_type)

        # Print Order Summary
        print("\nOrder Summary:")
        print(f"- Symbol: {symbol}")
        print(f"- Side: {side}")
        print(f"- Type: {order_type}")
        print(f"- Quantity: {quantity}")
        if order_type == "LIMIT":
            print(f"- Price: {price}")
        print()

        # Place the order based on type
        logger.info("Placing %s order: symbol=%s, side=%s, quantity=%s, price=%s", order_type, symbol, side, quantity, price)
        if order_type == "MARKET":
            response = place_market_order(symbol, side, quantity)
        else:  # LIMIT
            response = place_limit_order(symbol, side, quantity, price)
        
        logger.info("Order successful. Response: %s", response)
        
        # Print Order Response
        print("Order Response:")
        print(f"- orderId: {response.get('orderId', 'N/A')}")
        print(f"- status: {response.get('status', 'N/A')}")
        print(f"- executedQty: {response.get('executedQty', 'N/A')}")
        
        # Only print avgPrice if it is available in the response
        if 'avgPrice' in response:
            print(f"- avgPrice: {response.get('avgPrice')}")
            
        print("\nOrder placed successfully")

    except ValueError as e:
        logger.warning("Validation Error: %s", e)
        print(f"\nValidation Error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error("Execution Error: %s", getattr(e, 'message', str(e)))
        print(f"\nExecution Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
