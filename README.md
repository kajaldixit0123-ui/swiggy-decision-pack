# Swiggy Restaurant Catalog Decision Pack

## Run order (from the repository root)
```
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```
On Windows, use `py` instead of `python3`.

## Fingerprint
```
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## Why each cleaning rule is reasonable
1. Duplicates:  I have removed the duplicates otherwise their orders would be counted twice
2. Counting defects: It helps quantify the data-quality issues and measure exactly how much cleaning was required.
3. Standardising text: I standardised the names otherwise orders would be split across different names, giving inaccurate city or cuisine totals and misleading insights.
4. Impossible values: I replaced impossible values with the median because median is less affected by extreme or incorrect values (outliers), whereas the average can get skewed and become misleading.
5. Blank ratings: I kept restaurants with blank ratings and filled them with the mean rating, because deleting them would lose their valid order data, undercount total orders, and potentially miss important restaurants in our analysis.
6. Scope: I kept only the eight Tier-1 cities because the brief specifically asks for insights about Tier-1 cities. Including other cities would distort the cuisine and price-tier patterns, making the analysis irrelevant to the team's actual target market.
7. Price tier: Grouping prices into four tiers makes comparison easier, reveals order patterns, and helps identify which price segments perform best.

## Values computed before replacing anything
-The code fixed the impossible ratings first and then calculated the mean rating. This matters because ratings like 45 would artificially inflate the average and lead to incorrect values being used for missing ratings.

## AI help
The code in code/part_a.py, part_b.py and part_c.py was written by Claude. I ran it and checked the outputs.
