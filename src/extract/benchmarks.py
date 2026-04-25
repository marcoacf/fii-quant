import yfinance as yf

def get_benchmarks():
    tickers = ['^BVSP','GC=F','BTC-USD','BRL=X','^GSPC']
    df = yf.download(tickers, start='2024-01-01', auto_adjust=True, progress=False)
    out = df['Close'].reset_index()
    return out