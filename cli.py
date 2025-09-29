from bot import BasicBot
from validation import validate_symbol, get_symbol_filters, validate_quantity, validate_price

def run_cli():
    """Interactive CLI interface for placing orders."""
    bot = BasicBot(testnet=True)   
    ex_info = bot.get_exchange_info()

    print("Welcome to BasicBot CLI. Enter details to place an order (or 'quit' to exit).")

    while True:
        symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
        if symbol.lower() == 'quit':
            break
        if not validate_symbol(ex_info, symbol):
            print("Error: Invalid symbol.")
            continue

        filters = get_symbol_filters(ex_info, symbol)

        order_type = input("Order type (market/limit): ").strip().lower()
        if order_type not in ['market', 'limit']:
            print("Error: Invalid order type. Must be 'market' or 'limit'.")
            continue

        side = input("Side (buy/sell): ").strip().lower()
        if side not in ['buy', 'sell']:
            print("Error: Invalid side. Must be 'buy' or 'sell'.")
            continue

        try:
            quantity = float(input("Quantity: "))
        except ValueError:
            print("Error: Quantity must be a number.")
            continue

        price = None
        time_in_force = 'GTC'
        if order_type == 'limit':
            try:
                price = float(input("Price: "))
            except ValueError:
                print("Error: Price must be a number.")
                continue
            time_in_force = input("Time in force (GTC/IOC/FOK, default GTC): ").strip().upper() or 'GTC'
            if time_in_force not in ['GTC', 'IOC', 'FOK']:
                print("Error: Invalid timeInForce.")
                continue

        
        qty_valid, qty_msg = validate_quantity(filters, quantity, price)
        if not qty_valid:
            print(f"Error: {qty_msg}")
            continue
        if order_type == 'limit':
            price_valid, price_msg = validate_price(filters, price)
            if not price_valid:
                print(f"Error: {price_msg}")
                continue

        
        try:
            if order_type == 'market':
                order = bot.place_market_order(symbol, side, quantity)
            else:
                order = bot.place_limit_order(symbol, side, quantity, price, time_in_force)

            
            status = bot.get_order_status(symbol, order['orderId'])

           
            print("\nOrder Placed Successfully:")
            print(f"Order ID: {order['orderId']}")
            print(f"Symbol: {order['symbol']}")
            print(f"Type: {order['type']}")
            print(f"Side: {order['side']}")
            print(f"Requested Quantity: {order['origQty']}")
            if 'price' in order:
                print(f"Requested Price: {order['price']}")
            print(f"Executed Quantity: {status['executedQty']}")
            print(f"Average Price: {status['avgPrice']}")
            print(f"Status: {status['status']}")
            print("\n")
        except ValueError as ve:
            print(f"Validation Error: {ve}")
        except Exception as e:
            print(f"API Error: {e}")