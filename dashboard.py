from crypto_api import get_prices
from utils import display_prices, save_prices, check_alerts
import time

def run_dashboard(args):
    coins = args.coins
    thresholds = dict(zip(coins, args.thresholds)) if args.thresholds else {}
    interval = args.auto if args.auto else None

    while True:
        prices = get_prices(coins)
        if not prices:
            print("Failed to fetch prices. Retrying...")
            time.sleep(5)
            continue

        display_prices(prices)

        if thresholds:
            check_alerts(prices, thresholds)

        if args.save:
            save_prices(prices)

        if interval:
            print(f"Refreshing in {interval} seconds...\n")
            try:
                time.sleep(interval)
            except KeyboardInterrupt:
                print("\nStopped auto-refresh.")
                break
        else:
            break

from rich.live import Live
from rich.table import Table
import time
from crypto_api import get_prices

coins = ["bitcoin", "ethereum", "cardano"]

def live_dashboard(interval=10):
    with Live(refresh_per_second=1) as live:
        while True:
            prices = get_prices(coins)
            table = Table(title="Live Crypto Tracker")
            table.add_column("Coin", justify="left")
            table.add_column("Price (USD)", justify="right")
            table.add_column("24h Change (%)", justify="right")

            for coin, data in prices.items():
                change = data["usd_24h_change"]
                color = "green" if change >= 0 else "red"
                table.add_row(coin.capitalize(), f"${data['usd']:.2f}", f"[{color}]{change:.2f}[/{color}]")
            
            live.update(table)
            time.sleep(interval)

# live_dashboard(10)  # Uncomment to run

import tkinter as tk
from crypto_api import get_prices
from utils import check_alerts

coins = ["bitcoin", "ethereum", "cardano"]
thresholds = {"bitcoin": 40000, "ethereum": 2500}  # example

root = tk.Tk()
root.title("Crypto Tracker")

text = tk.Text(root, width=60, height=20)
text.pack()

def update_data():
    prices = get_prices(coins)
    text.delete("1.0", tk.END)
    for coin, data in prices.items():
        change = data["usd_24h_change"]
        color = "green" if change >= 0 else "red"
        text.insert(tk.END, f"{coin.capitalize()}: ${data['usd']:.2f} ({change:.2f}%)\n")
    
    # Alerts inside GUI
    check_alerts(prices, thresholds)
    
    root.after(30000, update_data)  # refresh every 30s

update_data()
root.mainloop()
