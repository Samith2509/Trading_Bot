# Binance Futures Testnet Trading Bot

## Description
A CLI-based automated trading bot designed for the Binance Futures Testnet. It supports placing both MARKET and LIMIT orders while featuring robust input validation, centralized logging, and a modular architecture.

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd trading_bot
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   Create a `.env` file in the project root with your Binance Futures Testnet credentials:
   ```env
   API_KEY=your_key
   API_SECRET=your_secret
   ```

## How to Run

You can run the bot from the command line using `cli.py`.

**Example MARKET order:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**Example LIMIT order:**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```

## Features
- MARKET and LIMIT orders
- BUY and SELL support
- CLI input handling
- Input validation
- Logging (`logs/app.log`)
- Error handling
- Modular project structure

## Project Structure
```
trading_bot/
├── cli.py                  # Main CLI entry point for executing orders
├── requirements.txt        # Project dependencies
├── .env.example            # Example configuration template
├── README.md               # Project documentation
├── logs/                   # Directory where application logs are stored
│   └── app.log             # Rotating log file
└── bot/                    # Core bot logic package
    ├── __init__.py         # Package initializer
    ├── client.py           # Handles Binance Futures API connection
    ├── orders.py           # Logic for submitting MARKET and LIMIT orders
    ├── validators.py       # Validates CLI arguments
    └── logging_config.py   # Configures logging setup
```

## Assumptions
- Using Binance Futures Testnet
- API keys are securely stored in the `.env` file
- Logging is enabled for tracking and debugging purposes
