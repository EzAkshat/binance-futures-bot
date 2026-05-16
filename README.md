# BasicBot — Binance Futures Trading Bot

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Binance-Futures%20Testnet-yellow?style=flat-square&logo=binance&logoColor=black" />
  <img src="https://img.shields.io/badge/python--binance-1.0.29-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" />
  <img src="https://img.shields.io/badge/Status-Testnet%20Only-red?style=flat-square" />
</p>

<p align="center">
  A clean, minimal, production-ready Python trading bot for the Binance USDT-M Futures Testnet.<br />
  Supports market and limit orders with built-in validation, structured logging, and automatic retries.
</p>

---

## Overview

BasicBot is a modular Python trading bot built for the [Binance Futures Testnet](https://testnet.binancefuture.com). It provides a clean CLI interface for placing, monitoring, and cancelling futures orders, with exchange-level validation and resilient error handling baked in.

> ⚠️ **Testnet Only** — This bot is configured exclusively for the Binance Futures Testnet. Do not use real API keys or live funds.

---

## Features

| Feature | Description |
|---|---|
| **Market Orders** | Instantly execute buy/sell at current market price |
| **Limit Orders** | Place orders at a specified price with GTC / IOC / FOK support |
| **Symbol Validation** | Verifies symbol existence against live exchange info |
| **Quantity & Price Validation** | Checks stepSize, tickSize, minQty, maxQty, and minNotional |
| **Auto Rounding** | Rounds qty/price to exchange-required precision automatically |
| **Structured Logging** | All actions logged to `bot.log` with timestamps — no secrets stored |
| **Retry Logic** | Exponential backoff retry on network/API failures via `tenacity` |
| **Interactive CLI** | Loop-based CLI to place orders without editing code |
| **Account Balance** | Query margin account balance by asset |
| **Order Management** | Fetch status, list open orders, cancel by order ID |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.9+ |
| Exchange API | [python-binance](https://github.com/sammchardy/python-binance) 1.0.29 |
| Retry Logic | [tenacity](https://github.com/jd/tenacity) 9.1.2 |
| Environment Config | [python-dotenv](https://github.com/theskumar/python-dotenv) |
| Async Support | aiohttp 3.12+ |
| Encryption | pycryptodome |

---

## Project Structure

```
binance-futures-bot/
├── bot.py            # Core bot class — all order & account methods
├── cli.py            # Interactive CLI loop
├── config.py         # API client setup (reads .env, sets testnet URLs)
├── logger.py         # Structured logger (file-based, no secrets)
├── main.py           # Entry point — runs validation tests then CLI
├── validation.py     # Symbol, quantity, price, and notional validators
├── requirements.txt  # Pinned dependencies
├── .env.example      # Template for environment variables
└── README.md         # This file
```

### Module Responsibilities

- **`bot.py`** — `BasicBot` class wrapping all Binance Futures API calls with retry decorators.
- **`config.py`** — Reads API credentials from `.env` and returns a configured `Client` pointed at the testnet.
- **`validation.py`** — Pure functions for validating orders against exchange filters (no API calls).
- **`logger.py`** — Singleton logger writing structured entries to `bot.log`.
- **`cli.py`** — Interactive loop that guides users through placing an order step by step.
- **`main.py`** — Runs a programmatic test suite then launches the CLI.

---

## Installation

### Prerequisites

- Python 3.9 or higher
- A [Binance Futures Testnet](https://testnet.binancefuture.com) account with API keys

### Steps

**1. Clone the repository**

```bash
git clone https://github.com/your-username/binance-futures-bot.git
cd binance-futures-bot
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## Environment Setup

**1. Copy the example environment file**

```bash
cp .env.example .env
```

**2. Open `.env` and add your Testnet API credentials**

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

> Get your testnet keys from [https://testnet.binancefuture.com](https://testnet.binancefuture.com) → API Management.
> If your balance is empty, use the testnet faucet on the same site.

---

## Usage

### Run Tests + CLI

```bash
python main.py
```

This will:
1. Validate the BTCUSDT symbol and its filters
2. Query your USDT balance
3. Place a sample limit order, fetch open orders, cancel it, and check status
4. Place a sample market order and check its status
5. Launch the interactive CLI

### Run CLI Only

```python
# In your own script
from cli import run_cli
run_cli()
```

### Use the Bot Programmatically

```python
from bot import BasicBot

bot = BasicBot(testnet=True)

# Place a market buy
order = bot.place_market_order('BTCUSDT', 'buy', 0.001)

# Place a limit sell
order = bot.place_limit_order('BTCUSDT', 'sell', 0.001, 80000.0, time_in_force='GTC')

# Check order status
status = bot.get_order_status('BTCUSDT', order['orderId'])

# Cancel an order
bot.cancel_order('BTCUSDT', order['orderId'])

# Get open orders
open_orders = bot.get_open_orders('BTCUSDT')

# Get account balance
balance = bot.get_account_balance('USDT')
```

---

## API Methods

All methods live on the `BasicBot` class and include automatic retry logic (up to 3 attempts with exponential backoff).

| Method | Parameters | Returns |
|---|---|---|
| `get_exchange_info()` | — | Cached exchange info dict |
| `place_market_order(symbol, side, quantity)` | `symbol: str`, `side: 'buy'/'sell'`, `quantity: float` | Order response dict |
| `place_limit_order(symbol, side, quantity, price, time_in_force)` | Above + `price: float`, `time_in_force: str` | Order response dict |
| `get_order_status(symbol, order_id)` | `symbol: str`, `order_id: int` | Order detail dict |
| `cancel_order(symbol, order_id)` | `symbol: str`, `order_id: int` | Cancellation response |
| `get_open_orders(symbol=None)` | `symbol: str` (optional) | List of open orders |
| `get_account_balance(asset=None)` | `asset: str` (optional) | List of balance dicts |

---

## Configuration

| Variable | File | Description |
|---|---|---|
| `BINANCE_API_KEY` | `.env` | Testnet API key from Binance Futures Testnet |
| `BINANCE_API_SECRET` | `.env` | Testnet API secret |
| `testnet=True` | `bot.py` / `cli.py` | Toggles testnet vs. mainnet URLs (keep `True`) |
| `log_file='bot.log'` | `logger.py` | Output path for the structured log file |

### Retry Configuration

Retries are configured per-method via `tenacity`:

```
Max attempts : 3
Min wait     : 4 seconds
Max wait     : 10 seconds
Backoff      : Exponential
Retries on   : ConnectionError, BinanceAPIException
```

---

## Logging

All actions are written to `bot.log` in the project root. Entries follow this format:

```
2025-05-16T10:23:45 - INFO - Action: PLACE_LIMIT_ORDER | Details: {'symbol': 'BTCUSDT', 'side': 'BUY', ...} | Response: {...}
2025-05-16T10:23:46 - ERROR - Action: GET_ORDER_STATUS | Details: {...} | Error: APIError(code=-2013)
```

> **Security note:** API keys and secrets are never logged. Only non-sensitive order parameters and responses are recorded.

---

## Validation Rules

| Check | Rule |
|---|---|
| Symbol | Must exist in exchange info |
| Quantity | Must be positive, within `[minQty, maxQty]`, and a multiple of `stepSize` |
| Price | Must be positive, ≥ `minPrice`, and a multiple of `tickSize` |
| Notional | `quantity × price` must meet `minNotional` (limit orders only) |
| Side | Must be `buy` or `sell` |
| Time in Force | Must be `GTC`, `IOC`, or `FOK` |

---

## Deployment

This bot is **testnet-only** by design. For any production adaptation:

1. Remove the testnet URL override in `config.py`
2. Replace testnet credentials with mainnet API keys (read-only or trade-only permissions recommended)
3. Add additional safeguards: position sizing, max loss limits, kill switches
4. Run behind a process manager like `systemd` or `supervisor`
5. Set up log rotation and alerting

> **Disclaimer:** Cryptocurrency trading involves significant financial risk. This codebase is provided for educational purposes only.

---

## Contributing

Contributions are welcome. To get started:

1. Fork this repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'feat: add your feature'`
4. Push to your branch: `git push origin feature/your-feature`
5. Open a Pull Request

Please keep PRs focused and include relevant test cases or CLI examples where applicable.

---

## Future Improvements

- [ ] Stop-limit order support
- [ ] Take-profit / stop-loss order pairing
- [ ] WebSocket price stream for real-time monitoring
- [ ] Position tracking and PnL calculation
- [ ] Unit test suite with mocked API responses
- [ ] Docker support for containerized deployment
- [ ] Telegram / Discord notifications on order fills

---

## License

This project is licensed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

---

## Contact & Support

> If you encounter issues or have questions, please open a [GitHub Issue](https://github.com/your-username/binance-futures-bot/issues).

For submission or collaboration inquiries, reach out with the subject line:
**"Junior Python Developer – Crypto Trading Bot"**

---

## Author

**Akshat Naik**

---

<p align="center">
  If this project helped you, consider giving it a ⭐ — it means a lot!<br /><br />
  Built for learning. Trade responsibly. Never use real funds with testnet code.
</p>