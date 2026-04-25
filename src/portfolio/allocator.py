import pandas as pd

def allocate(df, perfil='Moderado'):
    caixa = {'Conservador':0.30,'Moderado':0.15,'Arrojado':0.05}[perfil]
    fii_total = 1 - caixa
    df = df.copy()
    df['score'] = (df['ret_12m'].fillna(0)*0.4 + df['div_12m'].fillna(0)*0.4 - df['vol'].fillna(0)*0.2)
    df = df.sort_values('score', ascending=False).head(4)
    df['peso'] = fii_total / len(df)
    carteira = df[['ticker','peso']]
    carteira.loc[len(carteira)] = ['CDB_LIQUIDEZ', caixa]
    return carteira