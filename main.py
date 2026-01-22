import requests
import os
from dotenv import load_dotenv
load_dotenv()
import pandas as pd

API_KEY = os.environ.get("API_KEY")
url = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    "vs_currency": "usd",
    "order": "market_cap",
    "per_page": 50,
    "page": 1,
    "sparkline": False,
    "price_change_percentage": "24h,7d"
}
response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()

crypto_list = []
for coin in data:
    crypto_info = {
        "symbol": coin["symbol"].upper(),
        "id": coin["id"],
        "name": coin["name"],
        "price": f"${coin['current_price']:,.2f}" if coin['current_price'] else 'N/A',
        "market_cap": float(coin["market_cap"]),
        "24h Change (%)": f"{coin['price_change_percentage_24h']:.2f}%" if coin['price_change_percentage_24h'] else 'N/A',
        "ATH (USD)": f"${coin['ath']:,.2f}" if coin['ath'] else 'N/A',
        "ATH Date": coin['ath_date'][:10] if coin['ath_date'] else 'N/A'
    }
    crypto_list.append(crypto_info)

coin_names = [coin["name"].lower() for coin in crypto_list]

def find_coin(crypto_list, user_input):
    for coin in crypto_list:
        if (user_input.upper() == coin["symbol"] or
            user_input.lower() == coin["name"].lower() or
            user_input.lower() == coin.get("id", "").lower()):
            return coin
    return None
#
user_input1 = input("what coin do you want to compare? enter any coin name, symbol or ID (maximum of 3,separated by comma): ").strip()
compare_coin_list = user_input1.strip().split(',')

if len(compare_coin_list) > 3:
    print("please enter maximum of 3 names")
elif len(compare_coin_list) < 2:
    print("please enter at least 2 names")
else:

    inputted_coins = []

    for coin_input in compare_coin_list:
        coin = find_coin(crypto_list, coin_input)
        if coin:
            inputted_coins.append(coin)
        if len(inputted_coins) == len(compare_coin_list):
            print("\nComparison Results:")
            for coin in inputted_coins:
                print(f"{coin['name']} ({coin['symbol']}): {coin['price']}")

            prices = [float(coin['price'].replace('$', '').replace(',', '')) for coin in inputted_coins]
            max_price = float(max(prices))
            min_price = float(min(prices))
            max_coin = inputted_coins[prices.index(max_price)]
            min_coin = inputted_coins[prices.index(min_price)]
            print(f"\nHighest Price: {max_coin['name']} ({max_coin['symbol']}) - {max_coin['price']}")
            print(f"Lowest Price: {min_coin['name']} ({min_coin['symbol']}) - {min_coin['price']}")

            market_caps = [coin['market_cap'] for coin in inputted_coins]
            max_market_cap = max(market_caps)
            min_market_cap = min(market_caps)
            max_market_cap_coin = inputted_coins[market_caps.index(max_market_cap)]
            min_market_cap_coin = inputted_coins[market_caps.index(min_market_cap)]
            print(f"\nHighest Market Cap: {max_market_cap_coin['name']} ({max_market_cap_coin['symbol']}) - ${max_market_cap:,.0f}")
            print(f"Lowest Market Cap: {min_market_cap_coin['name']} ({min_market_cap_coin['symbol']}) - ${min_market_cap:,.0f}")

            h_change = [coin['24h Change (%)'] for coin in inputted_coins]
            max_h_change_cap = max(h_change)
            min_h_change_cap = min(h_change)
            max_h_change_coin = inputted_coins[h_change.index(max_h_change_cap)]
            min_h_change_coin = inputted_coins[h_change.index(min_h_change_cap)]
            print(f"\nHighest 24h Change: {max_h_change_coin['name']} ({max_h_change_coin['symbol']}) - {max_h_change_coin['24h Change (%)']}")
            print(f"Lowest 24h Change: {min_h_change_coin['name']} ({min_h_change_coin['symbol']}) - {min_h_change_coin['24h Change (%)']}")

df = pd.DataFrame(crypto_list)
df.to_csv("crypto_list.csv", index=False)