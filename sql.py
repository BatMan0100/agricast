import pandas as pd
import sqlite3

df = pd.read_csv("agmarknet_india_historical_prices_2024_2025.csv")

conn = sqlite3.connect("data.db")
df.to_sql("prices", conn, if_exists="replace", index=False)
conn.close()