from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
raw = root / "data" / "raw" / "wfp_food_prices_ken.csv"
out = root / "data" / "clean" / "staples_like_for_like.csv"

df = pd.read_csv(raw, skiprows=[1])

keep_markets = ["Nairobi", "Eldoret town (Uasin Gishu)", "Kisumu"]
keep = df[
    df["commodity"].isin(["Maize (white)", "Beans (dry)"])
    & (df["unit"] == "90 KG")
    & (df["pricetype"] == "Wholesale")
    & df["market"].isin(keep_markets)
].copy()

out.parent.mkdir(parents=True, exist_ok=True)
keep.to_csv(out, index=False)
print(keep.shape)
print(keep["commodity"].value_counts())
print(keep["market"].value_counts())
