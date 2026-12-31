# Chart specification

## Chart 1: Investment score by cuisine
- Question: Which cuisines deserve more catalog investment?
- Type and rule: sorted horizontal bar chart, because this is a comparison across categories.
- Axes: x = investment score (no unit, built from z-scores), y = cuisine.
- Baseline: zero, with negative scores to the left. Cutting the axis would exaggerate gaps (lie factor above 1).
- Colour: blue for the three picks, grey for the rest. Colour-blind friendly, no rainbow.

| cuisine | score |
|---|---|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Chart 2: Restaurants against mean orders
- Question: Which cuisines have high demand per restaurant without being crowded?
- Type and rule: scatter plot, because this shows a relationship between two numbers.
- Axes: x = restaurants (count), y = mean monthly orders per restaurant (orders). Each point is labelled with its cuisine.
- Baseline: both axes start at zero, so distances are not exaggerated.
- Colour: blue for the three picks, grey for the rest.

| cuisine | restaurants | mean_orders |
|---|---|---|
| North Indian | 192 | 508.3802 |
| Fast Food | 155 | 465.7677 |
| Biryani | 116 | 590.3534 |
| South Indian | 122 | 442.5410 |
| Chinese | 141 | 380.2979 |
| Pizza | 97 | 332.1134 |
| Mughlai | 75 | 332.2267 |
| Desserts | 96 | 219.3750 |
| Street Food | 72 | 282.4583 |
| Bakery | 70 | 242.1571 |
| Continental | 65 | 160.9846 |
| Healthy Bowls | 56 | 150.2679 |

## Chart 3: Mean orders by price tier
- Question: Are premium restaurants where the volume is?
- Type and rule: column chart, because this compares categories.
- Axes: x = price tier in price order (Budget, Mid, Premium, Luxe), y = mean monthly orders per restaurant (orders).
- Baseline: zero, because column height must be proportional to the value.
- Colour: one hue, darker for higher price tiers, because the tiers are ordered.

| price_tier | restaurants | mean_orders |
|---|---|---|
| Budget | 427 | 361.4941 |
| Mid | 582 | 433.1409 |
| Premium | 203 | 325.3695 |
| Luxe | 45 | 172.4222 |

## Dashboard
The layout is tiled so that no chart covers another. Chart 1 sits across the top, with charts 2 and 3 side by side below it. Chart 1 acts as the filter: clicking a cuisine highlights it in chart 2 and limits chart 3 to that cuisine. The reader gets one cuisine filter. The values shown for chart 3 are for all cuisines.
