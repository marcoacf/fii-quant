import yfinance as yf
from config.settings import FIIS
import pandas as pd

def get_dividends():
    rows = []
    for t in FIIS:
        s = yf.Ticker(t).dividends
        if len(s):
            temp = s.reset_index()
            temp.columns = ['date','value']
            temp['ticker'] = t
            rows.append(temp)
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()