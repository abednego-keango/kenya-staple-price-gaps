import pandas as pd

df = pd.read_csv("data/raw/wfp_food_prices_ken.csv")
print("rows, columns:", df.shape)
print("\ncolumn types:\n", df.dtypes)
print("\nmissing cells per column:\n", df.isna().sum())
print("\nblank-looking text:\n", (df.astype(str).apply(lambda s: s.str.strip() == "")).sum())
print("\ncommodities:\n", df["commodity"].value_counts())
print("\nunits:\n", df["unit"].value_counts())
print("\nprice types:\n", df["pricetype"].value_counts())
print("\nmarkets:\n", df["market"].value_counts())
print("\nprice min/max:", df["price"].min(), df["price"].max())
print("negative or zero prices:", ((df["price"] <= 0).sum()))
