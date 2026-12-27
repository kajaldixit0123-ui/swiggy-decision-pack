import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
from helpers import fmt
from part_a import build
from part_b import cuisine_table

BASE = (0.50, 0.30, -0.20)
ALTERNATIVES = {"demand": (0.70, 0.20, -0.10),
                "quality": (0.30, 0.50, -0.20),
                "headroom": (0.40, 0.20, -0.40)}

def zscore(column):
    return (column - column.mean()) / column.std()

def score(table, weights):
    out = table[["z_mean_orders", "z_mean_rating", "z_restaurants"]].copy()
    w_orders, w_rating, w_count = weights
    out["score"] = (w_orders * out["z_mean_orders"] + w_rating * out["z_mean_rating"]
                    + w_count * out["z_restaurants"])
    return out.sort_values(by="score", ascending=False)

if __name__ == "__main__":
    df, _ = build()
    table = cuisine_table(df)
    for col in ["mean_orders", "mean_rating", "restaurants"]:
        table["z_" + col] = zscore(table[col])

    base = score(table, BASE)
    base.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")
    picks = list(base.index[:3])
    tops = {name: list(score(table, w).index[:3]) for name, w in ALTERNATIVES.items()}
    stable = [p for p in picks if all(p in top for top in tops.values())]

    r = {}
    for i in range(3):
        r[f"pick_{i + 1}"] = picks[i]
    for i in range(3):
        r[f"pick_{i + 1}_score"] = float(base["score"].iloc[i])
    for name in ALTERNATIVES:
        r["top3_" + name] = "; ".join(tops[name])
    r["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    r["count_stable_in_all_four"] = len(stable)

    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in r.items():
            f.write(f"{key} = {fmt(value)}\n")