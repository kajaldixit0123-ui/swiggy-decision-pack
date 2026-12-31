# Executive memo

To: Category lead, Swiggy
Subject: Which three cuisines to invest in next

## Problem
We need to choose three cuisines for more catalog investment. Total orders favour cuisines with many restaurants: North Indian leads with 97609 orders from 192 restaurants.

## Challenge
The raw extract needed cleaning: 45 duplicate rows, 109 blank ratings and inconsistent city and cuisine spellings. The answer also depends on the weights used in the score. Small gaps need caution: Mughlai is only 0.0263 ahead of Desserts (0.2326 - 0.2063).

## Resolution
Invest first in Biryani (score 0.8050, 590.3534 mean monthly orders). It is the only pick in the top three under all four weight sets.

Treat South Indian (0.3730) and Mughlai (0.2326) as conditional picks, to be tested on a small scale before wider investment.

Caveat: the data is synthetic and covers one month. It cannot show that adding restaurants will raise orders; cause unknown.

Next step: the catalog onboarding manager to collect another month of listing data and rerun the scores by 31 January 2027.
