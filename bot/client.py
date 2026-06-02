import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import setup_logging

load_dotenv()
logger = setup_logging()

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not api_key or not api_secret:
            logger.error("API Credentials missing from .env file.")
            raise ValueError("API credentials missing. Please check your .env file.")
        
        # Initialize client explicitly pointing to the Futures Testnet URL
        self.client = Client(api_key, api_secret, testnet=True)
        # Force testnet base URL for futures
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
        
        logger.info("Binance Futures Testnet Client successfully initialized.")

    def place_futures_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """Sends an order request to the Binance Futures Testnet."""
        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()
        
        # Build payload dynamically based on order type
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }
        
        if order_type == "LIMIT":
            params["price"] = str(price)
            params["timeInForce"] = "GTC" # Good 'Til Cancelled (Required for Futures Limit orders)

        logger.info(f"Sending Order Request -> {side} {order_type} {quantity} {symbol} @ {price or 'Market'}")
        
        try:
            # Using the official futures API endpoint
            response = self.client.futures_create_order(**params)
            logger.info(f"Order Executed Successfully. OrderID: {response.get('orderId')}")
            return {"success": True, "data": response}
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: Code {e.code} - {e.message}")
            return {"success": False, "error": f"API Error [{e.code}]: {e.message}"}
        except Exception as e:
            logger.error(f"Network or unexpected error occurred: {str(e)}")
            return {"success": False, "error": f"Unexpected Error: {str(e)}"}