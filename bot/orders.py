from binance.exceptions import BinanceAPIException, BinanceOrderException
from bot.logging_config import setup_logger

logger = setup_logger()


def _log_request(symbol, side, order_type, quantity, price=None, stop_price=None):
    logger.debug(f"Order request => symbol={symbol} side={side} type={order_type} qty={quantity}"
                 + (f" price={price}" if price else "")
                 + (f" stop_price={stop_price}" if stop_price else ""))


def _parse_response(resp):
    return {
        "orderId": resp.get("orderId"),
        "symbol": resp.get("symbol"),
        "status": resp.get("status"),
        "side": resp.get("side"),
        "type": resp.get("type"),
        "executedQty": resp.get("executedQty"),
        "avgPrice": resp.get("avgPrice") or resp.get("price", "N/A"),
    }


def place_market_order(client, symbol, side, quantity):
    _log_request(symbol, side, "MARKET", quantity)
    try:
        resp = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity,
        )
        logger.debug(f"Raw response: {resp}")
        result = _parse_response(resp)
        logger.info(f"Market order placed | orderId={result['orderId']} status={result['status']} executedQty={result['executedQty']}")
        return result

    except BinanceOrderException as e:
        logger.error(f"Order rejected by Binance: {e}")
        raise
    except BinanceAPIException as e:
        logger.error(f"API error while placing market order: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    _log_request(symbol, side, "LIMIT", quantity, price=price)
    try:
        resp = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC",
        )
        logger.debug(f"Raw response: {resp}")
        result = _parse_response(resp)
        logger.info(f"Limit order placed | orderId={result['orderId']} status={result['status']} price={price}")
        return result

    except BinanceOrderException as e:
        logger.error(f"Order rejected by Binance: {e}")
        raise
    except BinanceAPIException as e:
        logger.error(f"API error while placing limit order: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise


def place_stop_limit_order(client, symbol, side, quantity, price, stop_price):
    _log_request(symbol, side, "STOP_LIMIT", quantity, price=price, stop_price=stop_price)
    try:
        resp = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce="GTC",
        )
        logger.debug(f"Raw response: {resp}")
        result = _parse_response(resp)
        logger.info(f"Stop-limit order placed | orderId={result['orderId']} status={result['status']} stopPrice={stop_price} price={price}")
        return result

    except BinanceOrderException as e:
        logger.error(f"Order rejected by Binance: {e}")
        raise
    except BinanceAPIException as e:
        logger.error(f"API error while placing stop-limit order: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise