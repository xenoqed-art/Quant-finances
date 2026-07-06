# -*- coding: utf-8 -*-
"""
Editor de Spyder

Este es un archivo temporal.
"""

import yfinance as yf
import datetime as dt
import pandas as pd 

# Create a stock of financial instruments to get all the data.
stocks = ["AMZN", "MSFT", "INTC"]
start = dt.datetime.today()-dt.timedelta(30)
end = dt.datetime.today()

# Data containers
cl_price = pd.DataFrame()
ohlcv_data = {}





# Looping over prices and creating a dataframe with close prices
for ticker in stocks:
    data = yf.download(ticker, start=start, end=end, multi_level_index=False)
    # Compatibility patch
    if "Adj Close" in data.columns:
        cl_price[ticker] = data["Adj Close"]
    else:
        cl_price[ticker] = data["Close"]

    
    
    
    
# Using a dictionary for all the dataframe
for ticker in stocks:
    data = yf.download(ticker, start=start, end=end, multi_level_index=False)
    
    # Make sure that Adj Close exists to evoyd errors in the course.
    if "Adj Close" not in data.columns:
        data["Adj Close"] = data["Close"]
        
    # Save the clean Data Frame into the Dictionary
    ohlcv_data[ticker] = data