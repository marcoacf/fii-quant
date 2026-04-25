from sqlalchemy import create_engine
from config.settings import DB_URL
engine = create_engine(DB_URL)

def save_df(df, table):
    df.to_sql(table, engine, if_exists='replace', index=False)