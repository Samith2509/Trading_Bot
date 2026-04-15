# bot/logging_config.py — Configures logging for the trading bot.
# Sets up log format, log level, and file output for audit trails.
# Call setup_logging() once at application startup (e.g. from cli.py).

import logging
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "app.log")
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"
LOG_LEVEL = logging.INFO


def setup_logging() -> None:
    """
    Initialise the root logger with:
      - A FileHandler  → logs/app.log  (INFO+)
      - A StreamHandler → stdout        (INFO+)

    Creates the 'logs/' directory automatically if it does not exist.
    Safe to call multiple times — handlers are only added once.
    """
    logger = logging.getLogger()

    # Avoid registering duplicate handlers on repeated calls.
    if logger.handlers:
        return

    os.makedirs(LOG_DIR, exist_ok=True)

    formatter = logging.Formatter(LOG_FORMAT)

    # --- File handler ---
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(LOG_LEVEL)
    file_handler.setFormatter(formatter)

    # --- Console handler ---
    console_handler = logging.StreamHandler()
    console_handler.setLevel(LOG_LEVEL)
    console_handler.setFormatter(formatter)

    logger.setLevel(LOG_LEVEL)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

