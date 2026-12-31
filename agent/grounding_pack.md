# Grounding pack

## Grounding data
| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Tier-1 listings after cleaning | 1257 | outputs/part_a_results.txt |
| 2 | Total monthly orders (Tier-1) | 480255 | outputs/part_a_results.txt |
| 3 | Mean monthly orders per restaurant | 382.0644 | outputs/part_a_results.txt |
| 4 | Duplicate rows removed | 45 | outputs/part_a_results.txt |
| 5 | Top cuisine by total orders | North Indian, 97609 | outputs/part_b_results.txt |
| 6 | Top cuisine by mean orders | Biryani, 590.3534 | outputs/part_b_results.txt |
| 7 | Premium vs Mid mean orders | 325.3695 vs 433.1409, H0 rejected | outputs/part_b_results.txt |
| 8 | Pizza vs Mughlai mean orders | 332.1134 vs 332.2267, p = 0.4979, H0 not rejected | outputs/part_b_results.txt |
| 9 | Top three by score | Biryani 0.8050, South Indian 0.3730, Mughlai 0.2326 | outputs/part_c_results.txt |
| 10 | Picks stable under all weight sets | Biryani only | outputs/part_c_results.txt |

## Decision guidelines
1. Do not recommend a cuisine on total orders alone.
2. Treat a difference tested one-tailed as real only if p < 0.05.
3. Failing to reject H0 does not prove two cuisines are equal.
4. Treat South Indian and Mughlai as conditional picks, because they are not stable.
5. Do not claim cause: the data is a single monthly snapshot and shows correlation only.
