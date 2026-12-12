"""Task 03 - build the management dashboard from retail-sales-raw.csv.
Run: python build_dashboard.py retail-sales-raw.csv   -> dashboard.html, expected-net-sales.csv
Cleaning rules are the same as Task 01 (483 rows). Definitions are assumptions listed in README.md."""
import sys, json, pandas as pd
src = sys.argv[1] if len(sys.argv) > 1 else "retail-sales-raw.csv"
raw = pd.read_csv(src, dtype=str, keep_default_na=False)
df = raw.drop_duplicates().copy()                       # exact duplicate rows
df["date"] = pd.to_datetime(df["date"], errors="coerce")  # 'invalid-date' -> NaT
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")  # blank -> NaN
df = df.dropna(subset=["date", "unit_price"]).copy()
df["category"] = df["category"].str.strip().str.title()   # 'home ' -> 'Home'
for c in ["quantity", "unit_cost", "returned"]:
    df[c] = pd.to_numeric(df[c])
df["kept"] = 1 - df["returned"]                         # returned orders excluded from net sales
df["gross"] = df.quantity * df.unit_price
df["net"] = df.gross * df.kept
df["cost"] = df.quantity * df.unit_cost * df.kept
df["month"] = df.date.dt.strftime("%Y-%m")
agg = (df.groupby(["month", "region", "category"])
         .agg(orders=("order_id", "count"), returns=("returned", "sum"), units=("quantity", "sum"),
              gross=("gross", "sum"), net=("net", "sum"), cost=("cost", "sum")).round(2).reset_index())
rng = [df.date.min().strftime("%Y-%m-%d"), df.date.max().strftime("%Y-%m-%d")]
print(len(raw), "raw ->", len(df), "clean rows; range", rng)
tmpl = open("template.html", encoding="utf-8").read()
open("dashboard.html", "w", encoding="utf-8").write(
    tmpl.replace("__DATA__", json.dumps(agg.to_dict("records"))).replace("__RANGE__", json.dumps(rng)))
rows = [("All", df.net.sum())] + [(r, g.net.sum()) for r, g in df.groupby("region")]
pd.DataFrame(rows, columns=["filter", "expected_net_sales"]).round(2).to_csv("expected-net-sales.csv", index=False)
print(pd.DataFrame(rows, columns=["filter", "expected_net_sales"]).round(2))
print(df.groupby("month").net.sum().round(2).to_dict())