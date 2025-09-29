from bot import BasicBot
from cli import run_cli

if __name__ == "__main__":
    bot = BasicBot()
    ex_info = bot.get_exchange_info()
    from validation import validate_symbol, get_symbol_filters, validate_quantity, validate_price

    symbol = 'BTCUSDT'
    if validate_symbol(ex_info, symbol):
        filters = get_symbol_filters(ex_info, symbol)
        print("Filters for BTCUSDT:", filters)

        qty_valid, msg = validate_quantity(filters, 0.001)
        print("Quantity 0.001 valid?", qty_valid, msg)

        qty_valid, msg = validate_quantity(filters, 0.0005)
        print("Quantity 0.0005 valid?", qty_valid, msg)

        price_valid, msg = validate_price(filters, 50000.0)
        print("Price 50000 valid?", price_valid, msg)

        balances = bot.get_account_balance('USDT')
        print("USDT Balance:", balances)
        try:
            limit_order = bot.place_limit_order('BTCUSDT', 'buy', 0.001, 10000.0)  # Low price so it doesn't fill immediately
            print("Limit Order Response:", limit_order)

            open_orders = bot.get_open_orders('BTCUSDT')
            print("Open Orders for BTCUSDT:", open_orders)

            cancel_response = bot.cancel_order('BTCUSDT', limit_order['orderId'])
            print("Cancel Response:", cancel_response)

            status = bot.get_order_status('BTCUSDT', limit_order['orderId'])
            print("Order Status after Cancel:", status)

            market_order = bot.place_market_order('BTCUSDT', 'buy', 0.001)
            print("Market Order Response:", market_order)
            market_status = bot.get_order_status('BTCUSDT', market_order['orderId'])
            print("Market Order Status:", market_status)
        except ValueError as ve:
            print("Validation Error:", ve)
        except Exception as e:
            print("API Error:", e)
    else:
        print("Symbol invalid")

    run_cli()