# Part B Findings

## (a) Top cuisine

North Indian has the highest total orders (97609), while Biryani has the highest mean orders per restaurant (590.3534). They differ because North Indian has 192 restaurants and Biryani has only 116, so having more restaurants contributes to a higher total number of orders, even though each Biryani restaurant receives more orders on average.

## (b) Price tier and best cell

Mid-tier restaurants have the highest average monthly orders (433.1409). The strongest cuisine-price combination is Biryani in the Mid tier, with an average of 627.2469 monthly orders per restaurant. This suggests that Mid-tier Biryani restaurants are performing particularly well.

## (c) Test 1: Premium vs Mid

H0: Premium restaurants receive the same or more monthly orders on average than Mid-tier restaurants.

H1: Premium restaurants receive fewer monthly orders on average than Mid-tier restaurants.

alpha = 0.05

p-value = 0.0000 (rounded to 4 decimals)

Decision: I reject H0 because the p-value (0.0000) is below 0.05. Premium restaurants average 325.3695 orders and Mid restaurants average 433.1409.

A Type I error here would mean the team might wrongly reduce investment or marketing support for Premium restaurants.

## (d) Test 2: Pizza vs Mughlai

H0: Pizza restaurants receive the same or more monthly orders on average than Mughlai restaurants.

H1: Pizza restaurants receive fewer monthly orders on average than Mughlai restaurants.

alpha = 0.05

p-value = 0.4979 (Pizza mean 332.1134, Mughlai mean 332.2267)

Decision: I fail to reject H0 because the p-value (0.4979) is above 0.05.
This does not prove that the two cuisines are equal, or that Pizza does at least as well as Mughlai, because not finding a statistically significant difference is different from proving the two cuisines are equal.

A Type II error here would mean the team might fail to investigate Pizza's weaker performance or provide support to improve its orders.

## (e) Lurking variable

A possible lurking variable is cuisine type, because some cuisines, such as Biryani, may receive more orders regardless of their price tier. So the data shows a correlation between price tier and orders, not that price causes the difference.
