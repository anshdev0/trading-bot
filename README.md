# Binance Futures Testnet Trading Bot

A CLI tool to place orders on Binance Futures Testnet (USDT-M). Supports market, limit, and stop-limit orders.

---

## Setup

**1. Clone the repo and install dependencies**

```bash
git clone https://github.com/yourusername/trading_bot.git
cd trading_bot
pip install -r requirements.txt
```

**2. Get your Testnet API credentials**

- Go to https://testnet.binancefuture.com
- Register/login and generate an API key + secret from the dashboard

**3. Create a `.env` file in the project root**

```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

Don't commit this file. It's in `.gitignore`.

---

## How to Run

### Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

### Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01 --price 85000
```

### Stop-Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --qty 0.01 --price 84000 --stop-price 84500
```

---

## Output Example

```
--- Order Request ---
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
---------------------

--- Order Response ---
  Order ID     : 389417
  Status       : FILLED
  Executed Qty : 0.01
  Avg Price    : 84321.5
----------------------

✓ Order placed successfully
```

---

## Logs

All requests, responses, and errors are logged to `logs/trading.log`.

The log file rotates at 5MB and keeps up to 3 backups so it never gets out of hand.

---

## Project Structure

```
trading_bot/
  bot/
    client.py         # Binance client setup
    orders.py         # Order placement logic
    validators.py     # Input validation
    logging_config.py # Log setup
  cli.py              # Entry point
  logs/
    trading.log
  .env                # API keys (not committed)
  requirements.txt
  README.md
```

---

## Assumptions

- All orders are placed on USDT-M Futures Testnet, not Spot
- Quantity precision depends on the symbol — Binance will reject if it's off (e.g. BTCUSDT requires max 3 decimal places)
- Stop-limit orders use Binance's `STOP` futures order type with `GTC` time-in-force
- The `.env` file must be present before running — no fallback to hardcoded keys