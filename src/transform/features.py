import pandas as pd

def build_features(prices, dividends):
    piv = prices.pivot(index='date', columns='ticker', values='price')
    ret12 = piv.pct_change(252).iloc[-1]
    vol = piv.pct_change().std()*252**0.5
    feats = pd.DataFrame({'ticker':ret12.index,'ret_12m':ret12.values,'vol':vol.values})
    if not dividends.empty:
        dy = dividends.groupby('ticker')['value'].sum().reset_index(name='div_12m')
        feats = feats.merge(dy, on='ticker', how='left').fillna(0)
    return feats