import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("data/orders.csv")

engine = create_engine("sqlite:///orders.db")
df.to_sql("orders", engine, if_exists="replace", index=False)

print("Data loaded into database")
