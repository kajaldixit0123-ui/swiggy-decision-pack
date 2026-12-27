import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
import pandas as pd
from helpers import welch_test, fmt
from part_a import build

ALPHA = 0.05

def cuisine_table(df):
    g = df.groupby("cuisine")
    table = pd.DataFrame({"restaurants": g["monthly_orders"].count(),
                          "total_orders": g["monthly_orders"].sum().astype(int),
                          "mean_orders": g["monthly_orders"].mean(),
                          "mean_rating": g["rating"].mean()})
    return table.sort_values(by="total_orders", ascending=False)

def tier_table(df):
    g = df.groupby("price_tier")["monthly_orders"]
    table = pd.DataFrame({"restaurants": g.count(), "total_orders": g.sum().astype(int),
                          "mean_orders": g.mean()})
    return table.sort_values(by="mean_orders", ascending=False)

def cell_table(df):
    df = df.copy()
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    g = df.groupby("cell")["monthly_orders"]
    table = pd.DataFrame({"restaurants": g.count(), "mean_orders": g.mean()})
    table = table[table["restaurants"] >= 10]
    return table.sort_values(by="mean_orders", ascending=False)

if __name__ == "__main__":
    df, _ = build()
    cuisines, tiers, cells = cuisine_table(df), tier_table(df), cell_table(df)
    cuisines.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tiers.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cells.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    by_mean = cuisines.sort_values(by="mean_orders", ascending=False)
    r = {"top_cuisine_by_total_orders": cuisines.index[0],
         "top_cuisine_total_orders": int(cuisines["total_orders"].iloc[0]),
         "top_cuisine_by_mean_orders": by_mean.index[0],
         "top_cuisine_mean_orders": float(by_mean["mean_orders"].iloc[0]),
         "top_price_tier_by_mean_orders": tiers.index[0]}
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        r["mean_orders_" + name] = float(tiers.loc[name, "mean_orders"])
    r["cells_with_10_or_more"] = len(cells)
    r["best_cell"] = cells.index[0]
    r["best_cell_mean_orders"] = float(cells["mean_orders"].iloc[0])

    tests = [("test1", "price_tier", "Premium", "Mid"), ("test2", "cuisine", "Pizza", "Mughlai")]
    for name, column, first, second in tests:
        a = df[df[column] == first]["monthly_orders"]
        b = df[df[column] == second]["monthly_orders"]
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        r[name + "_mean_a"] = float(mean_a)
        r[name + "_mean_b"] = float(mean_b)
        r[name + "_t"] = float(t)
        r[name + "_df"] = float(dof)
        r[name + "_p_one_tail"] = float(p)
        r[name + "_reject_h0"] = bool(p < ALPHA)

    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in r.items():
            f.write(f"{key} = {fmt(value)}\n")