from dotenv import load_dotenv
import os
load_dotenv()
DB_URL = os.getenv('DB_URL', 'sqlite:///fii.db')
START_DATE = '2024-01-01'
FIIS = ['HGLG11.SA','MXRF11.SA','KNRI11.SA','XPLG11.SA','HSML11.SA','SPXS11.SA']