# Binance Trading Bot 🚀

## Description
This is a Python-based trading bot that interacts with the Binance Futures Testnet API. It allows users to place Market and Limit orders using both CLI arguments and an interactive UI.

## Features
- Market & Limit order support
- BUY / SELL functionality
- CLI + Interactive UI
- Input validation
- Logging system
- Error handling

## Setup
1. Clone repository
2. Install dependencies:
   pip install -r requirements.txt

3. Add your API keys in `.env` file

## Usage

### CLI Mode
python bot/cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### UI Mode
python bot/cli.py

## Tech Stack
- Python
- Binance API
- Rich (UI)

## Author
Tamal Tapas Ghosh
