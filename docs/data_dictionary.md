# Data Dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Listing number | Whole number | Restaurant Data Management team | Duplicate restaurant IDs could cause two different restaurants to be confused, leading to incorrect records, counts, or order reporting. |
| restaurants_raw | restaurant_name | Name of the restaurant | Text | Restaurant Data Management team | Different outlets may share the same name, causing records or orders to be incorrectly combined if names are used as unique identifiers. |
| restaurants_raw | city | City of the listing | 8 Tier-1 and 4 Tier-2 cities | Location Data Management team | The 24 different city spellings for 12 cities could split one city's records across multiple names, leading to incorrect city-wise totals. |
| restaurants_raw | cuisine | Main cuisine | 12 cuisines | Restaurant Category Management team | 21 different spellings for 12 cuisines could split the same cuisine into separate categories, leading to incorrect cuisine-wise restaurant counts and totals. |
| restaurants_raw | price_for_two | Typical price for two people | INR | Restaurant Data Management team | 13 impossible prices above INR 3000 could distort price-tier classification and restaurant counts in each price tier. |
| restaurants_raw | rating | Average customer rating | 0 to 5 | Customer Experience team | 14 impossible ratings above 5 and 109 blank ratings could make average restaurant ratings inaccurate or misleading. |
| restaurants_raw | rating_count | Number of ratings behind the rating | Whole number | Customer Experience team | A 5.0 rating based on only 5 people may not reliably represent customer satisfaction, leading to misleading comparisons between restaurants. |
| restaurants_raw | monthly_orders | Orders received in one month | Whole number, 0 or more | Restaurant Growth team | 13 negative order values could reduce the calculated total monthly orders and produce inaccurate order-performance reports. |
| restaurants_raw | is_chain | Whether the restaurant belongs to a chain | Yes or No | Restaurant Data Management team | 89 rows had values other than exactly Yes or No, which could cause incorrect chain classification and an inaccurate chain share. |
