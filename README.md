# trading_bot
# Simplified Binance Futures Testnet Trading Bot

A Python-based CLI tool to interact with the Binance Futures Testnet (USDT-M) API securely. Built as a coding assignment for Primetrade.ai.

## Architecture & Design
- **`bot/client.py`**: Manages API communication and abstracts error catching.
- **`bot/validators.py`**: Intercepts structural logic errors before hitting network protocols to minimize API ban risks.
- **`bot/logging_config.py`**: Centralized structured logging writing to standard streams and persistent text logs.
- **`cli.py`**: Orchestrates argument processing and implements an alternative UX interactive fallback.

---

## Setup Instructions

1. **Clone the Repo & Navigate Inside:**
```bash
   git clone <your-repo-link>
   cd trading_bot