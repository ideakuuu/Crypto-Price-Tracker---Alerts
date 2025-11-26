import pandas as pd
from datetime import datetime
import requests

def display_prices(prices):
    print("\n--- CRYPTO DASHBOARD ---")
    for coin, data in prices.items():
        price = data["usd"]
        change = data["usd_24h_change"]
        print(f"{coin.capitalize():<10} Price: ${price:.2f}  24h Change: {change:.2f}%")
    print("-" * 40)

def save_prices(prices, filename="crypto_prices.csv"):
    df = pd.DataFrame([
        {"coin": coin, "price": data["usd"], "change_24h": data["usd_24h_change"], "timestamp": datetime.now()}
        for coin, data in prices.items()
    ])
    df.to_csv(filename, index=False, mode="a", header=not pd.io.common.file_exists(filename))
    print(f"Prices saved to {filename}")

def check_alerts(prices, thresholds, bot_token=None, chat_id=None):
    for coin, limit in thresholds.items():
        if coin in prices:
            current = prices[coin]["usd"]
            if current >= limit:
                alert_msg = f"⚠️ ALERT: {coin.capitalize()} price reached ${current:.2f} (threshold ${limit})"
                print(alert_msg)
                if bot_token and chat_id:
                    send_telegram_message(bot_token, chat_id, alert_msg)

def send_telegram_message(bot_token, chat_id, message):
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    data = {"chat_id": chat_id, "text": message}
    response = requests.post(url, data=data)
    if response.status_code != 200:
        print("Failed to send Telegram message:", response.text)
import smtplib
from email.mime.text import MIMEText

def send_email(sender_email, sender_pass, recipient_email, subject, message):
    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(sender_email, sender_pass)
        server.sendmail(sender_email, recipient_email, msg.as_string())

import json
from datetime import datetime

def save_json(prices, filename="crypto_prices.json"):
    data = []
    try:
        with open(filename, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        pass

    data.append({"timestamp": str(datetime.now()), "prices": prices})

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
    print(f"Prices saved to {filename}")

import sqlite3

def save_sqlite(prices, db_name="crypto_prices.db"):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS prices (
            coin TEXT,
            price REAL,
            change_24h REAL,
            timestamp TEXT
        )
    """)
    for coin, data in prices.items():
        c.execute("INSERT INTO prices VALUES (?, ?, ?, ?)",
                  (coin, data["usd"], data["usd_24h_change"], str(datetime.now())))
    conn.commit()
    conn.close()
    print(f"Prices saved to {db_name}")

import importlib
import importlib.util

_spec_console = importlib.util.find_spec("rich.console")
_spec_table = importlib.util.find_spec("rich.table")

if _spec_console and _spec_table:
    rich_console = importlib.import_module("rich.console")
    rich_table = importlib.import_module("rich.table")
    Console = rich_console.Console
    Table = rich_table.Table
    RICH_AVAILABLE = True
else:
    RICH_AVAILABLE = False

    class Table:
        def __init__(self, title=None):
            self.title = title
            self.columns = []
            self.rows = []

        def add_column(self, name, justify="left"):
            self.columns.append((name, justify))

        def add_row(self, *args):
            self.rows.append(args)

    class Console:
        def print(self, table):
            if getattr(table, "title", None):
                print(table.title)
            widths = [len(col[0]) for col in table.columns]
            for row in table.rows:
                for i, cell in enumerate(row):
                    widths[i] = max(widths[i], len(str(cell)))
            header = " | ".join(col[0].ljust(widths[i]) for i, col in enumerate(table.columns))
            print(header)
            print("-" * len(header))
            for row in table.rows:
                line = " | ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(row))
                print(line)

console = Console()

def display_rich(prices):
    table = Table(title="Crypto Tracker")
    table.add_column("Coin", justify="left")
    table.add_column("Price (USD)", justify="right")
    table.add_column("24h Change (%)", justify="right")

    for coin, data in prices.items():
        change = data["usd_24h_change"]
        if RICH_AVAILABLE:
            color = "green" if change >= 0 else "red"
            change_str = f"[{color}]{change:.2f}[/{color}]"
        else:
            change_str = f"{change:.2f}"
        table.add_row(coin.capitalize(), f"${data['usd']:.2f}", change_str)

    console.print(table)

import tkinter as tk
from crypto_api import get_prices
from utils import display_prices

def run_gui():
    root = tk.Tk()
    root.title("Crypto Tracker")

    coins = ["bitcoin", "ethereum", "cardano"]

    text = tk.Text(root, width=50, height=20)
    text.pack()

    def update_data():
        prices = get_prices(coins)
        text.delete("1.0", tk.END)
        for coin, data in prices.items():
            text.insert(tk.END, f"{coin.capitalize()}: ${data['usd']:.2f} ({data['usd_24h_change']:.2f}%)\n")
        root.after(30000, update_data)  # refresh every 30 seconds

    update_data()
    root.mainloop()

import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

def send_telegram_message(message):
    # Only use your bot token from config.py
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        return
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
    response = requests.post(url, data=data)
    if response.status_code != 200:
        print("Failed to send Telegram message:", response.text)

def check_alerts(prices, thresholds):
    from utils import send_email  # if email alerts are used

    for coin, limit in thresholds.items():
        if coin in prices:
            current = prices[coin]["usd"]
            if current >= limit:
                alert_msg = f"⚠️ ALERT: {coin.capitalize()} price reached ${current:.2f} (threshold ${limit})"
                print(alert_msg)
                
                # Telegram alert
                send_telegram_message(alert_msg)  # <-- uses token from config.py
                
                # Email alert (optional)
                send_email(f"Crypto Alert: {coin.capitalize()}", alert_msg)
