import pandas as pd
from pathlib import Path

raw = Path("data/raw/wfp_food_prices_ken.csv")
out = Path("data/clean/staples_maize_beans.csv")

df = pd.read_csv(raw)
keep_names = ["Maize (white)", "Beans (dry)"]
sub = df[df["commodity"].isin(keep_names)].copy()
sub = sub[sub["priceflag"].str.lower() == "actual"]

print("kept rows:", len(sub))
print(sub.groupby(["commodity", "unit", "pricetype"]).size())

out.parent.mkdir(parents=True, exist_ok=True)
sub.to_csv(out, index=False)
print("saved:", out)
