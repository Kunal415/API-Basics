import requests
import json

def compare_cryptos(coins):
    print("\nCrypto Comparison\n")
    for coin in coins:
        url = f"https://api.coinpaprika.com/v1/tickers/{coin}"
        response = requests.get(url)
        data = response.json()
        price = data["quotes"]["USD"]["price"]
        print(f"{data['name']}: ${price:,.2f}")

def create_post():
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {"title": "My Post", "body": "Content"}
    response = requests.post(url, json=payload)
    print("POST Response:", response.json())

def save_results(data):
    with open("results.json", "w") as f:
        json.dump(data, f, indent=2)

compare_cryptos(["btc-bitcoin", "eth-ethereum"])
create_post()
