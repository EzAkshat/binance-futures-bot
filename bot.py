from config import get_api_client
from logger import setup_logger, log_action
from validation import get_symbol_filters, validate_symbol, validate_quantity, validate_price, round_to_precision
from binance.exceptions import BinanceAPIException
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import requests  # For ConnectionError

class BasicBot:
    def __init__(self, testnet=True):
        self.logger = setup_logger()
        self.client = get_api_client(testnet)
        self.exchange_info = None
        log_action(self.logger, 'INFO', 'BOT_INIT', {'testnet': testnet})

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=10),
        retry=retry_if_exception_type((requests.exceptions.ConnectionError, BinanceAPIException))
    )
    def get_exchange_info(self):
        """Fetch and cache symbol filters."""
        if self.exchange_info is None:
            try:
                self.exchange_info = self.client.futures_exchange_info()
                log_action(self.logger, 'INFO', 'GET_EXCHANGE_INFO', {}, response=self.exchange_info)
            except Exception as e:
                log_action(self.logger, 'ERROR', 'GET_EXCHANGE_INFO', {}, error=str(e))
                raise
        return self.exchange_info

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=10),
        retry=retry_if_exception_type((requests.exceptions.ConnectionError, BinanceAPIException))
    )
    def place_market_order(self, symbol, side, quantity):
        """Place a market order; returns order details."""
        if side.upper() not in ['BUY', 'SELL']:
            raise ValueError("Side must be 'buy' or 'sell'")
        ex_info = self.get_exchange_info()
        symbol_upper = symbol.upper()
        if not validate_symbol(ex_info, symbol_upper):
            raise ValueError(f"Invalid symbol: {symbol}")
        filters = get_symbol_filters(ex_info, symbol_upper)
        qty_valid, msg = validate_quantity(filters, quantity)
        if not qty_valid:
            raise ValueError(f"Invalid quantity: {msg}")
        quantity = round_to_precision(quantity, filters['stepSize'])
        try:
            params = {
                'symbol': symbol_upper,
                'side': side.upper(),
                'type': 'MARKET',
                'quantity': quantity
            }
            response = self.client.futures_create_order(**params)
            log_action(self.logger, 'INFO', 'PLACE_MARKET_ORDER', params, response=response)
            return response
        except BinanceAPIException as e:
            log_action(self.logger, 'ERROR', 'PLACE_MARKET_ORDER', params, error=str(e))
            raise
        except Exception as e:
            log_action(self.logger, 'ERROR', 'PLACE_MARKET_ORDER', params, error=str(e))
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=10),
        retry=retry_if_exception_type((requests.exceptions.ConnectionError, BinanceAPIException))
    )
    def place_limit_order(self, symbol, side, quantity, price, time_in_force='GTC'):
        """Place a limit order; returns order details."""
        if side.upper() not in ['BUY', 'SELL']:
            raise ValueError("Side must be 'buy' or 'sell'")
        if time_in_force.upper() not in ['GTC', 'IOC', 'FOK']:
            raise ValueError("timeInForce must be 'GTC', 'IOC', or 'FOK'")
        ex_info = self.get_exchange_info()
        symbol_upper = symbol.upper()
        if not validate_symbol(ex_info, symbol_upper):
            raise ValueError(f"Invalid symbol: {symbol}")
        filters = get_symbol_filters(ex_info, symbol_upper)
        qty_valid, msg = validate_quantity(filters, quantity, price)
        if not qty_valid:
            raise ValueError(f"Invalid quantity: {msg}")
        price_valid, msg = validate_price(filters, price)
        if not price_valid:
            raise ValueError(f"Invalid price: {msg}")
        quantity = round_to_precision(quantity, filters['stepSize'])
        price = round_to_precision(price, filters['tickSize'])
        try:
            params = {
                'symbol': symbol_upper,
                'side': side.upper(),
                'type': 'LIMIT',
                'quantity': quantity,
                'price': price,
                'timeInForce': time_in_force.upper()
            }
            response = self.client.futures_create_order(**params)
            log_action(self.logger, 'INFO', 'PLACE_LIMIT_ORDER', params, response=response)
            return response
        except BinanceAPIException as e:
            log_action(self.logger, 'ERROR', 'PLACE_LIMIT_ORDER', params, error=str(e))
            raise
        except Exception as e:
            log_action(self.logger, 'ERROR', 'PLACE_LIMIT_ORDER', params, error=str(e))
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=10),
        retry=retry_if_exception_type((requests.exceptions.ConnectionError, BinanceAPIException))
    )
    def get_order_status(self, symbol, order_id):
        """Retrieve order status/details."""
        symbol_upper = symbol.upper()
        try:
            params = {'symbol': symbol_upper, 'orderId': order_id}
            response = self.client.futures_get_order(**params)
            log_action(self.logger, 'INFO', 'GET_ORDER_STATUS', params, response=response)
            return response
        except BinanceAPIException as e:
            log_action(self.logger, 'ERROR', 'GET_ORDER_STATUS', params, error=str(e))
            raise
        except Exception as e:
            log_action(self.logger, 'ERROR', 'GET_ORDER_STATUS', params, error=str(e))
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=10),
        retry=retry_if_exception_type((requests.exceptions.ConnectionError, BinanceAPIException))
    )
    def cancel_order(self, symbol, order_id):
        """Cancel a specified order."""
        if not symbol:
            raise ValueError("Symbol is required")
        symbol_upper = symbol.upper()
        try:
            params = {'symbol': symbol_upper, 'orderId': order_id}
            response = self.client.futures_cancel_order(**params)
            log_action(self.logger, 'INFO', 'CANCEL_ORDER', params, response=response)
            return response
        except Exception as e:
            log_action(self.logger, 'ERROR', 'CANCEL_ORDER', params, error=str(e))
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=10),
        retry=retry_if_exception_type((requests.exceptions.ConnectionError, BinanceAPIException))
    )
    def get_open_orders(self, symbol=None):
        """List open orders for a symbol or all."""
        try:
            params = {'symbol': symbol.upper()} if symbol else {}
            response = self.client.futures_get_open_orders(**params)
            log_action(self.logger, 'INFO', 'GET_OPEN_ORDERS', params, response=response)
            return response
        except Exception as e:
            log_action(self.logger, 'ERROR', 'GET_OPEN_ORDERS', params, error=str(e))
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=10),
        retry=retry_if_exception_type((requests.exceptions.ConnectionError, BinanceAPIException))
    )
    def get_account_balance(self, asset=None):
        """Return margin/balance info."""
        try:
            response = self.client.futures_account_balance()
            if asset:
                response = [bal for bal in response if bal['asset'] == asset.upper()]
            log_action(self.logger, 'INFO', 'GET_ACCOUNT_BALANCE', {'asset': asset}, response=response)
            return response
        except Exception as e:
            log_action(self.logger, 'ERROR', 'GET_ACCOUNT_BALANCE', {'asset': asset}, error=str(e))
            raise