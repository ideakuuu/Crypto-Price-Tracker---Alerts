import argparse
from dashboard import run_dashboard

def main():
    parser = argparse.ArgumentParser(description="Crypto Tracker CLI Tool")
    parser.add_argument("--coins", nargs="+", default=["bitcoin","ethereum","cardano"], help="List of coins to track")
    parser.add_argument("--thresholds", type=float, nargs="+", help="Price alert thresholds in same order as coins")
    parser.add_argument("--save", action="store_true", help="Save prices to CSV")
    parser.add_argument("--auto", type=int, help="Auto-refresh every X seconds")
    args = parser.parse_args()

    run_dashboard(args)

if __name__ == "__main__":
    main()
