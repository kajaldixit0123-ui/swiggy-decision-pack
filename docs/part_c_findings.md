# Part C Findings

## (a) Three recommended cuisines

| Cuisine | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|
| Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

## (b) Stability of the picks

Stable: Biryani, because it appears in the top three under all weight sets.

Not stable: South Indian and Mughlai, because each one does not appear in two of the weight sets.

For the picks that are not stable, I would try something smaller first and check the results.

## (c) Gap between third and fourth

The gap between Mughlai and Desserts is 0.2326 - 0.2063 = 0.0263. This gap is small compared with the gap between first and second (0.4320), which means Mughlai is only slightly ahead of Desserts, so we cannot be very confident that Mughlai is truly better than Desserts.

## (d) Caveat and limitation

Caveat: A high score does not prove that opening a new Biryani restaurant will automatically bring high orders, because correlation is not causation.

Limitation: The data is a single monthly snapshot of listings, so we cannot identify trends, seasonal patterns, or know whether the same results would hold in other months.
