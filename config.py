# config.py

import os

# Telegram Bot configuration (from environment variables in Render)
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Tracking configuration
TRACKED_COINS = ["bitcoin", "ethereum", "solana"]
THRESHOLDS = {"bitcoin": 45000, "solana": 120}

CHECK_INTERVAL = 60  # seconds

# Optional email configuration
EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECIPIENT = os.getenv("EMAIL_RECIPIENT")
