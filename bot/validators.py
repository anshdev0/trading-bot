VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}


def validate_order(symbol, side, order_type, quantity, price=None):
    errors = []

    if not symbol or not isinstance(symbol, str):
        errors.append("Symbol is required and must be a string (e.g. BTCUSDT)")
    else:
        symbol = symbol.upper().strip()
        if len(symbol) < 5:
            errors.append(f"'{symbol}' doesn't look like a valid symbol")

    side = side.upper().strip() if side else ""
    if side not in VALID_SIDES:
        errors.append(f"Side must be BUY or SELL, got '{side}'")

    order_type = order_type.upper().strip() if order_type else ""
    if order_type not in VALID_ORDER_TYPES:
        errors.append(f"Order type must be one of {VALID_ORDER_TYPES}, got '{order_type}'")

    try:
        quantity = float(quantity)
        if quantity <= 0:
            errors.append("Quantity must be greater than 0")
    except (TypeError, ValueError):
        errors.append(f"Invalid quantity: '{quantity}'")

    if order_type in ("LIMIT", "STOP_LIMIT"):
        if price is None:
            errors.append(f"Price is required for {order_type} orders")
        else:
            try:
                price = float(price)
                if price <= 0:
                    errors.append("Price must be greater than 0")
            except (TypeError, ValueError):
                errors.append(f"Invalid price: '{price}'")

    if errors:
        raise ValueError("\n".join(errors))

    return symbol, side, order_type, quantity, price