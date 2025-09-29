import math

def get_symbol_filters(exchange_info, symbol):
    """Extract filters for a specific symbol from exchange_info."""
    for sym in exchange_info.get('symbols', []):
        if sym['symbol'] == symbol.upper():
            filters = {}
            for f in sym.get('filters', []):
                if f['filterType'] == 'PRICE_FILTER':
                    filters['tickSize'] = float(f['tickSize'])
                    filters['minPrice'] = float(f['minPrice'])
                elif f['filterType'] == 'LOT_SIZE':
                    filters['stepSize'] = float(f['stepSize'])
                    filters['minQty'] = float(f['minQty'])
                    filters['maxQty'] = float(f['maxQty'])
                elif f['filterType'] == 'NOTIONAL':
                    filters['minNotional'] = float(f['minNotional'])
            return filters
    return None

def validate_symbol(exchange_info, symbol):
    """Check if symbol exists."""
    return get_symbol_filters(exchange_info, symbol) is not None

def validate_quantity(filters, quantity, price=None):
    """Validate quantity: positive, min/max, stepSize, and minNotional if price given."""
    if quantity <= 0:
        return False, "Quantity must be positive"
    if quantity < filters['minQty'] or quantity > filters['maxQty']:
        return False, f"Quantity must be between {filters['minQty']} and {filters['maxQty']}"
    step = filters['stepSize']
    if step > 0:
        rounded_qty = round(quantity / step) * step
        if not math.isclose(quantity, rounded_qty, rel_tol=1e-9, abs_tol=1e-8):
            return False, f"Quantity must be multiple of stepSize {step}"
    if price and 'minNotional' in filters:
        notional = quantity * price
        if notional < filters['minNotional']:
            return False, f"Notional value {notional} below min {filters['minNotional']}"
    return True, ""

def validate_price(filters, price):
    """Validate price: positive, minPrice, tickSize."""
    if price <= 0:
        return False, "Price must be positive"
    if price < filters['minPrice']:
        return False, f"Price must be at least {filters['minPrice']}"
    tick = filters['tickSize']
    if tick > 0:
        rounded_price = round(price / tick) * tick
        if not math.isclose(price, rounded_price, rel_tol=1e-9, abs_tol=1e-8):
            return False, f"Price must be multiple of tickSize {tick}"
    return True, ""

def round_to_precision(value, precision):
    """Round value to nearest precision (tickSize or stepSize)."""
    if precision == 0:
        return value
    return round(value / precision) * precision