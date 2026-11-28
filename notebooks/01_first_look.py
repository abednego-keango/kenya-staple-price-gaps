import pandas as pd

df = pd.read_csv("data/raw/wfp_food_prices_ken.csv")
print("rows:", len(df))
print("columns:", list(df.columns))
print(df["commodity"].value_counts().head(15))
print(df["pricetype"].value_counts())
print(df["market"].value_counts().head(10))
