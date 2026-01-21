
from flask import Flask, render_template, redirect, url_for, request, jsonify
# from cassandra.cluster import Cluster # Cassandra disabled for local demo
import time
from operator import itemgetter
# import pandas as pd
# import numpy as np
import time
import json
import datetime
import calendar
import random
import pytz
from pytz import timezone
utc=pytz.utc
eastern=pytz.timezone('US/Eastern')


app = Flask(__name__)

# --- Mock Data Generators ---
STOCKS = ['AAPL', 'GOOGL', 'AMZN', 'MSFT', 'TSLA', 'FB', 'NFLX', 'NVDA']
TWEETS = [
    "Just bought more $STOCK! 🚀",
    "Why is $STOCK down today? 😭",
    "$STOCK looking bullish on the 4h chart.",
    "Can't believe the news about $STOCK.",
    "$STOCK to the moon!",
    "Shorting $STOCK right now.",
    "What do you guys think about $STOCK earnings?",
    "Holding $STOCK forever.",
    "Sold my $STOCK bags.",
    "Market is crazy, $STOCK allows is steady."
]
USERS = ['trader123', 'investor_guy', 'wallstreet_kid', 'crypto_king', 'stock_guru']

def get_random_sentiment():
    return random.uniform(-1, 1)

def get_random_stock():
    return random.choice(STOCKS)

def get_random_tweet(stock):
    return random.choice(TWEETS).replace("$STOCK", stock)

# --- Routes ---

@app.route('/')
@app.route('/welcome')
def welcome():
    # Attempt to load static resources - in a real deployment these would be handled automatically or via CDN
    # url_for('static', filename='jquery.datetimepicker.css')
    # url_for('static', filename='jquery.datetimepicker.js')
    return render_template("main.html")

@app.route('/live_streaming')
def live_streaming():
    # Mock data for top trending
    data2 = []
    # Generate 5 random trending stocks
    current_trending = random.sample(STOCKS, 5)
    
    for stock in current_trending:
        freq = random.randint(10, 100)
        sentiment = get_random_sentiment()
        
        if sentiment > 0.2:
            color = 'green'
        elif sentiment < -0.2:
            color = 'red'
        else:
            color = 'blue'
            
        # Format: [ticker, frequency, color, ticker]
        temp = [stock, freq, color, stock]
        data2.append(temp)
    
    # Sort by frequency
    data2.sort(key=lambda x: x[1], reverse=True)

    # Mock data for recent tweets
    text = []
    author = []
    dateTime = []
    
    for _ in range(10):
        stock = get_random_stock()
        text.append(get_random_tweet(stock))
        author.append(random.choice(USERS))
        
        now = datetime.datetime.now()
        dt_str = now.strftime('%Y-%m-%d %H:%M:%S')
        dateTime.append(dt_str)
        
    return jsonify(data=data2, text=text, author=author, dateTime=dateTime)   


@app.route('/live_streaming_tweets')
def live_streaming_tweets():
    text = []
    for _ in range(10):
        stock = get_random_stock()
        text.append(get_random_tweet(stock))
    return jsonify(data=text)   

@app.route('/top_trending_hour/<datetime1>')
def top_trending_hour(datetime1):    
    # Just return random trending data regardless of the date for the demo
    print(f"Requested trending for: {datetime1}")
    
    data = []
    current_trending = random.sample(STOCKS, 5)
    
    for stock in current_trending:
        freq = random.randint(50, 500)
        sentiment = get_random_sentiment()
        
        if sentiment > 0.2:
            color = 'green'
        elif sentiment < -0.2:
            color = 'red'
        else:
            color = 'blue'
            
        temp = [stock, freq, color, stock]
        data.append(temp)      
        
    data.sort(key=lambda x: x[1], reverse=True)
    return jsonify(data=data)  

@app.route('/get_count_chart/<stockName>')
def get_count_chart(stockName):
    # Mock time series data provided for the last 60 minutes
    data1 = [] # Frequency
    data2 = [] # Sentiment
    
    now = datetime.datetime.utcnow()
    
    for i in range(60):
        t = now - datetime.timedelta(minutes=i)
        ts_ms = calendar.timegm(t.timetuple()) * 1000
        
        freq = random.randint(0, 50)
        sent = 0
        raw_sent = get_random_sentiment()
        if raw_sent > 0.2: sent = 1
        elif raw_sent < -0.2: sent = -1
        
        data1.append([ts_ms, freq])
        data2.append([ts_ms, sent])

    data1.reverse()
    data2.reverse()
    text = 'Number of tweets/sentiment for ' + stockName

    return jsonify(data1=data1, data2=data2, text=text)   


@app.route('/get_correlation_chart/<stockName>')
def get_correlation_chart(stockName):
    # Mock OHLC data + Mention frequency
    data = [] # OHLC
    data1 = [] # Frequency
    
    now = datetime.datetime.utcnow()
    
    price = random.uniform(100, 200)
    
    for i in range(60): # 60 points
        t = now - datetime.timedelta(minutes=i)
        ts_ms = calendar.timegm(t.timetuple()) * 1000
        
        # Random walk for price
        change = random.uniform(-1, 1)
        open_p = price
        close_p = price + change
        high_p = max(open_p, close_p) + random.uniform(0, 0.5)
        low_p = min(open_p, close_p) - random.uniform(0, 0.5)
        price = close_p
        
        # [timestamp, open, high, low, close]
        data.append([ts_ms, open_p, high_p, low_p, close_p])
        
        # Frequency
        freq = random.randint(0, 50)
        data1.append([ts_ms, freq])

    data.reverse()
    data1.reverse() # Frequency needs to align? Original code reversed it.

    text = 'Stock Price/ Mentions for ' + stockName

    return jsonify(data1=data, data2=data1, text=text)   
    
if __name__ == '__main__':
    print("Starting Mock MarketSentimentAI Server...")
    print("Note: This is running in DEMO mode with mock data.")
    app.run(debug=True, port=5000)
