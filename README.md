# Stock Alert & News Bot

A customizable Python automation tool to track any stock’s daily price changes and send SMS alerts with the latest news.  
You can set the target stock symbol, company name, fluctuation threshold, and all credentials via environment variables.


## Features

- Monitor any stock’s daily price changes using AlphaVantage API
- Fetch top news headlines about the company from NewsAPI when price change exceeds your set threshold (default: 5%)
- Send concise SMS alerts with price movement and news via Twilio SMS
- All configuration (stock symbol, company name, threshold, API keys, phone numbers) is managed via `.env` – no code change needed


## How to Use

1. Clone this repo.
2. Create a `.env` file with your own credentials and desired settings (see `.env.example`).
3. Install requirements: pip install -r requirements.txt
4. Run: python main.py

## Environment Variables

Set these in your `.env` file:
STOCK=TSLA
COMPANY_NAME=Tesla Inc
THRESHOLD=5
ALPHAVANTAGE_API_KEY=your_alphavantage_key
NEWSAPI_KEY=your_newsapi_key
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_FROM=your_twilio_number
TWILIO_TO=your_phone_number

*Created by Tabasom*
