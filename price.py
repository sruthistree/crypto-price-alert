import winsound
import requests
import time
from plyer import notification  # For popup alert

def get_binance_price(symbol="BTCUSDT"):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        return float(data["price"])
    except requests.exceptions.RequestException:
        print("⚠ Could not fetch Binance price.")
        return None

def get_coinbase_price(symbol="BTC-USD"):
    url = f"https://api.coinbase.com/v2/prices/{symbol}/spot"
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        return float(data["data"]["amount"])
    except requests.exceptions.RequestException:
        print("⚠ Could not fetch Coinbase price.")
        return None

while True:
    print("\n⏳ Checking prices...")
    binance_price = get_binance_price()
    coinbase_price = get_coinbase_price()
    
    if binance_price and coinbase_price:
        difference = abs(binance_price - coinbase_price)
        print(f"Binance: {binance_price} | Coinbase: {coinbase_price} | Diff: {difference:.2f}")
        
        if difference > 20:  # Alert threshold
            print("🚨 ALERT: Price difference is big!")
            
            # Popup notification
            notification.notify(
                title="Crypto Price Alert 🚨",
                message=f"Price difference is {difference:.2f} USD!",
                timeout=5  # Notification disappears after 5 seconds
            )
    else:
        print("❌ Could not fetch one or both prices. Retrying...")
    
    time.sleep(10)
