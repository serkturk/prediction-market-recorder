import requests

url = "https://external-api.kalshi.com/trade-api/v2/markets?status=open&limit=5&mve_filter=exclude"
response = requests.get(url)
response_dict = response.json()

for market in response_dict['markets']:
    print(f"Title: {market['title']}")
    print(f"Ticker: {market['ticker']}")
    print(f"Yes bid: ${market['yes_bid_dollars']}")
    print(f"Yes ask: ${market['yes_ask_dollars']}")
    print(f"Contracts traded so far: {market['volume_fp']}")
    print('-' * 50)
