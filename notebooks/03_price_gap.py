from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
src = root / "data" / "clean" / "staples_like_for_like.csv"
out = root / "data" / "clean" / "nairobi_source_gaps.csv"

df = pd.read_csv(src)
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.to_period("M")

nairobi = df[df["market"] == "Nairobi"][["month", "commodity", "price"]].rename(columns={"price": "nairobi_kes"})
sources = df[df["market"] != "Nairobi"][["month", "commodity", "market", "price"]].rename(columns={"price": "source_kes", "market": "source_market"})

gaps = sources.merge(nairobi, on=["month", "commodity"], how="inner")
gaps["gap_kes"] = gaps["nairobi_kes"] - gaps["source_kes"]
gaps.to_csv(out, index=False)

print(gaps.groupby(["source_market", "commodity"])["gap_kes"].mean())
print("rows", len(gaps))
