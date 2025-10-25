import requests
from twilio.rest import Client
import os
from dotenv import load_dotenv

load_dotenv()

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

ALPHAVANTAGE_API_KEY = os.getenv("ALPHAVANTAGE_API_KEY")
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")
account_sid = os.getenv("account_sid")
auth_token = os.getenv("auth_token")
from_number = os.getenv("from_number")
to_number = os.getenv("to_number")

alphavantage_parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": ALPHAVANTAGE_API_KEY,
}

newsapi_parameters = {
    "apiKey": NEWSAPI_KEY,
    "q": COMPANY_NAME,
    "language": "en"
}


alphavantage_response = requests.get(url="https://www.alphavantage.co/query", params=alphavantage_parameters)
alphavantage_response.raise_for_status()
data = alphavantage_response.json()["Time Series (Daily)"]
data_list = list(data.values())
yesterday_price = float(data_list[0]["4. close"])
previous_day_price = float(data_list[1]["4. close"])
fluctuation = round(((previous_day_price-yesterday_price)/yesterday_price)*100, 2)
title_massage = ""
print(fluctuation)
if fluctuation >= 0:
    title_massage = f"TSLA: 🔺{fluctuation}%"
else:
    title_massage = f"TSLA: 🔻{fluctuation}%"

if abs(fluctuation) >= 5:
    newsapi_response = requests.get(url="https://newsapi.org/v2/everything", params=newsapi_parameters)
    newsapi_response.raise_for_status()
    articles = newsapi_response.json()["articles"]
    three_articles = articles[:3]
    print(three_articles)
    for news in three_articles:
        client = Client(account_sid, auth_token)
        body_massage = f"{title_massage}\nHeadline:{news['title']} \nBrief: {news['description']}"
        message = client.messages.create(
            body=body_massage,
            from_=from_number,
            to=to_number,
        )
    print("sent")

