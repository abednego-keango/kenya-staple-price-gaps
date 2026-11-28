import pandas as pd
from pathlib import Path

df = pd.read_csv("data/clean/staples_maize_beans.csv")
df["date"] = pd.to_datetime(df["date"])

# Wholesale only, 90 KG bags (most comparable bulk quotes)
w = df[(df["pricetype"] == "Wholesale") & (df["unit"] == "90 KG")].copy()

nairobi = (
    w[w["market"] == "Nairobi"]
    .groupby(["date", "commodity", "unit"])["price"]
    .mean()
    .rename("nairobi_kes")
)

sources = ["Eldoret town (Uasin Gishu)", "Kisumu"]
src = (
    w[w["market"].isin(sources)]
    .groupby(["date", "commodity", "unit", "market"])["price"]
    .mean()
    .reset_index()
    .rename(columns={"price": "source_kes", "market": "source_market"})
)

gap = src.merge(nairobi, on=["date", "commodity", "unit"])
gap["gap_kes"] = gap["nairobi_kes"] - gap["source_kes"]
gap.to_csv("data/clean/nairobi_source_gaps.csv", index=False)
print(gap.head())
print("mean gap by source:")
print(gap.groupby(["commodity", "source_market"])["gap_kes"].mean())
