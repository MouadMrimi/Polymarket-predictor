import requests
import json
response= requests.get(url="https://gamma-api.polymarket.com/markets",params={"limit":5})
data= response.json()
for market in data:
    print(market["question"])
    

