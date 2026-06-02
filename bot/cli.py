import argparse
import sys
from bot.validators import validate_inputs
from bot.client import BinanceFuturesClient

def interactive_prompt():
    """Bonus: Enhanced CLI UX - standard interactive fallbacks if arguments aren't provided"""
    print("\n--- Interactive Trading Bot Prompt ---")
    symbol = input("Enter Symbol (e.g., BTCUSDT): ").strip().upper()
    side = input("Enter Side (BUY/SELL): ").strip().upper()
    order_type = input("Enter Order Type (MARKET/LIMIT): ").strip().upper()
    try:
        quantity = float(input("Enter Quantity: ").strip())
        price = None
        if order_type == "LIMIT":
            price = float(input("Enter Price: ").strip())
        return symbol, side, order_type, quantity, price
    except ValueError:
        print("\n[Error]: Quantity and Price must be valid numbers.")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot CLI Execution")
    parser.add_init = False 
    
    parser.add_argument("--symbol", type=str, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", type=str, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--qty", type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (Required if type is LIMIT)")
    
    args = parser.parse_args()

    # If no programmatic CLI flags are passed, initiate the Interactive Prompt UX (Bonus feature)
    if not any([args.symbol, args.side, args.type, args.qty]):
        symbol, side, order_type, quantity, price = interactive_prompt()
    else:
        symbol, side, order_type, quantity, price = args.symbol, args.side, args.type, args.qty, args.price

    # 1. Validation Layer
    try:
        validate_inputs(symbol, side, order_type, quantity, price)
    except ValueError as val_err:
        print(f"\n❌ Validation Failure: {val_err}")
        sys.exit(1)

    # 2. Execution Layer
    print("\nConnecting to Binance Futures Testnet API...")
    try:
        bot_client = BinanceFuturesClient()
        result = bot_client.place_futures_order(symbol, side, order_type, quantity, price)
        
        print("\n" + "="*40)
        if result["success"]:
            data = result["data"]
            print("🚀 ORDER PLACED SUCCESSFULLY")
            print(f"Order ID:      {data.get('orderId')}")
            print(f"Status:        {data.get('status')}")
            print(f"Executed Qty:  {data.get('executedQty')}")
            print(f"Avg Price:     {data.get('avgPrice', 'N/A')} (Requested: {price or 'MARKET'})")
        else:
            print("❌ ORDER PLACEMENT FAILED")
            print(f"Reason: {result['error']}")
        print("="*40 + "\n*Details have been appended to logs/trading_bot.log*\n")

    except Exception as e:
        print(f"\n❌ System Failure: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()