import requests
import time
import logging

logging.basicConfig(level=logging.INFO)

def safe_request(url, retries=3):
    for attempt in range(retries):
        try:
            logging.info(f"Attempt {attempt+1} for {url}")
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print("Error:", e)
            time.sleep(1)
    return None

def validate_crypto(data):
    return "quotes" in data and "USD" in data["quotes"]

url = "https://api.coinpaprika.com/v1/tickers/btc-bitcoin"
data = safe_request(url)

if data and validate_crypto(data):
    print("Bitcoin Price:", data["quotes"]["USD"]["price"])
else:
    print("Invalid crypto data")
