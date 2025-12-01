import requests
import pandas as pd

url = "https://api.coingecko.com/api/v3/coins/markets"

params = {
    "vs_currency": "usd",  # convert price to USD
    "order": "market_cap_desc",  # sort by top market cap
    "per_page": 10,  # fetch top 10 cryptos
    "page": 1,
    "sparkline": False
}

response = requests.get(url, params=params)

data = response.json()

crypto_data = []
for coin in data:
    crypto_data.append([
        coin["name"],
        coin["symbol"],
        coin["current_price"],
        coin["market_cap"],
        coin["price_change_percentage_24h"],
        coin["total_volume"]
    ])

df = pd.DataFrame(crypto_data, columns=[
    "Name", "Symbol", "Price (USD)", "Market Cap",
    "24h Change (%)", "Total Volume"
])

df.to_csv("crypto_market_data.csv", index=False)

