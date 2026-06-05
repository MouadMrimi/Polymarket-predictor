from textwrap import indent
import requests
import json
import pandas as pd

def pull_market(closed=False,max_markets=10000):
    response = requests.get("https://gamma-api.polymarket.com/markets/keyset", params={"limit": 100,"closed":closed})
    data= response.json()
    c=data["next_cursor"]
    all_markets=data["markets"]
    while c and len(all_markets) < max_markets :
        newdata=requests.get("https://gamma-api.polymarket.com/markets/keyset", params={"limit": 100,"after_cursor":c,"closed":closed})
        newdatajs=newdata.json()
        all_markets+=newdatajs["markets"]
        c=newdatajs.get("next_cursor")
    print(all_markets[0]['events'][0].keys())
    for e in all_markets:
        events = e.get("events", [])
        if events and len(events) > 0:
            e["EventCategory"] = events[0].get("category")
            e["EventTitle"] = events[0].get("title")
        else:
            e["EventCategory"] = None
            e["EventTitle"] = None
        e.pop("events", None)

    return all_markets

features=['id', 'question', 'resolutionSource', 'endDate', 'liquidity', 'startDate'
        , 'description', 'outcomes', 'outcomePrices', 'volume' , 'orderMinSize', 'volumeNum'
        , 'liquidityNum', 'volume24hr', 'volume1wk', 'volume1mo', 'volume1yr', 'makerBaseFee'
        , 'takerBaseFee','EventCategory','EventTitle', 'lastTradePrice', 'groupItemTitle', 'spread', 'oneWeekPriceChange'
        , 'oneMonthPriceChange', 'oneYearPriceChange', 'bestBid', 'bestAsk', 'feeSchedule', 'oneDayPriceChange'
        , 'oneHourPriceChange', 'eventStartTime']

Market_active=pd.DataFrame(pull_market(False))
active_markets=Market_active[[f for f in features if f in Market_active.columns]]
active_markets.to_csv("active_markets.csv",index=False)

Market_closed=pd.DataFrame(pull_market(True))
closed_markets=Market_closed[[f for f in features if f in Market_closed.columns]]
closed_markets.to_csv("closed_markets.csv",index=False)

