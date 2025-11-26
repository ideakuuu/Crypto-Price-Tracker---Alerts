# worker.py

import time
from crypto_api import get_prices
from utils import check_alerts
from config import TRACKED_COINS, THRESHOLDS, CHECK_INTERVAL

def run_worker():
    print("🚀 Crypto Tracker Worker Started...")
    while True:
        try:
            prices = get_prices(TRACKED_COINS)
            check_alerts(prices, THRESHOLDS)
            print("Checked prices successfully.")
        except Exception as e:
            print("Error in worker:", e)
        
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    run_worker()
