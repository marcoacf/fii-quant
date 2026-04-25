import yfinance as yf
import pandas as pd
from config.settings import FIIS, START_DATE

def get_prices():
    df = yf.download(FIIS, start=START_DATE, auto_adjust=True, progress=False)
    close = df['Close'].stack().reset_index()
    close.columns = ['date','ticker','price']
    return close