import sys
sys.path.insert(0, ".")
import os
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

RAW = "data/restaurants_raw.csv"
TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                 "calcutta": "Kolkata", "madras": "Chennai"}

def clean_city(value):
    text = value.strip().lower()
    return CITY_SYNONYMS.get(text, text.title())

def clean_cuisine(value):
    text = value.strip().lower().replace("-", " ")
    if text == "fastfood":
        text = "fast food"
    return text.title()

def clean_chain(value):
    return 1 if value.strip().lower() in ("yes", "y") else 0

def price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"

def build():
    """Return (cleaned Tier-1 table, results dictionary in the required key order)."""
    raw = load_csv(RAW)
    df = drop_exact_duplicates(raw).copy()                      # rule 1
    r = {"raw_rows": len(raw), "duplicate_rows": len(raw) - len(df), "rows_after_dedupe": len(df)}

    # rule 2: count defects before any change
    r["blank_rating"] = int(df["rating"].isna().sum())
    r["impossible_rating"] = int((df["rating"] > 5).sum())
    r["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    r["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    r["distinct_city_spellings_before"] = count_distinct(df["city"])
    r["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])

    # rule 3: standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    r["distinct_city_after"] = count_distinct(df["city"])
    r["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # rule 4: all three medians are computed before anything is replaced
    med_rating = df.loc[df["rating"] <= 5, "rating"].median()
    med_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    med_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    r["median_valid_rating"] = float(med_rating)
    r["median_valid_price"] = float(med_price)
    r["median_valid_orders"] = float(med_orders)
    df["price_for_two"] = df["price_for_two"].astype(float)
    df["monthly_orders"] = df["monthly_orders"].astype(float)
    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders

    # rule 5: mean is computed after rule 4 and before filling
    mean_rating = df["rating"].mean()
    r["mean_rating_observed"] = float(mean_rating)
    df["rating"] = df["rating"].fillna(mean_rating)

    # rule 6: scope
    tier1 = df[df["city"].isin(TIER1)].copy()
    r["tier1_rows"] = len(tier1)
    r["tier2_rows_excluded"] = len(df) - len(tier1)

    # rule 7: price tier
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)
    r["chain_restaurants"] = int(tier1["is_chain"].sum())
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        r["tier_" + name] = int((tier1["price_tier"] == name).sum())
    r["total_monthly_orders"] = int(tier1["monthly_orders"].sum())
    r["mean_monthly_orders"] = float(tier1["monthly_orders"].mean())
    r["mean_rating_clean"] = float(tier1["rating"].mean())
    return tier1, r

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    raw = load_csv(RAW)
    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"restaurants_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n")
        f.write(f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n")
    _, results = build()
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    # needed for the data dictionary (is_chain risk)
    dedup = drop_exact_duplicates(raw)
    print("non-standard is_chain rows:", int((~dedup["is_chain"].isin(["Yes", "No"])).sum()))