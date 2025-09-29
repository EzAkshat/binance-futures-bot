# BasicBot: Reusable Python Trading Bot for Binance Futures Testnet

## Overview
A CLI-based trading bot for Binance USDT-M Futures Testnet using python-binance. Supports market/limit orders, validation, logging, and error retries. Uses Testnet only—never use real keys or funds.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Create `.env` from `.env.example` and add your Testnet API keys (from https://testnet.binancefuture.com).
3. Add fake funds via Testnet faucet if needed.

## Run
- Tests: `python main.py` (validates, places sample orders, checks status/cancel).
- Interactive CLI: Runs automatically after tests in `main.py`, or import and call `run_cli()`.

## Features
- Orders: Market (buy/sell), Limit (with price, timeInForce).
- Validation: Symbol existence, qty/price precision, minNotional.
- Logging: Structured entries in `bot.log` (no secrets).
- Error Handling: Retries on network/API issues.
- Testnet Only: Confirmed—no real trading.

## Example CLI Session
[Paste the example above]

## Sample bot.log
[Paste a few log lines from your tests]

## Notes
- For real use, extend with more features (e.g., stop-limit).
- Submit via GitHub or zip to specified emails with subject "Junior Python Developer – Crypto Trading Bot".