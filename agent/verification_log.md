# Verification log

## Claims from the guided reply
| # | Claim | Checked against | Verdict |
|---|---|---|---|
| 1 | Biryani has the highest mean monthly orders, 590.35 | outputs/part_b_results.txt: top_cuisine_mean_orders = 590.3534 | supported |
| 2 | Biryani's investment score is 0.8050, the highest | outputs/part_c_results.txt: pick_1_score = 0.8050 | supported |
| 3 | Biryani is the only pick stable under all weight sets | outputs/part_c_results.txt: stable_in_all_four = Biryani | supported |
| 4 | South Indian ranks second with 0.3730 | outputs/part_c_results.txt: pick_2_score = 0.3730 | supported |
| 5 | Mughlai ranks third with 0.2326 | outputs/part_c_results.txt: pick_3_score = 0.2326 | supported |
| 6 | North Indian has the highest total orders, 97,609 | outputs/part_b_results.txt: top_cuisine_total_orders = 97609 | supported |
| 7 | Biryani is recommended with "High" confidence | agent/grounding_pack.md: no confidence scale given | unsupported |

## Defects found
1. Baseline: it recommends regional Indian, Korean and Mexican food, none of which is among the 12 cuisines in this dataset.
2. Baseline: it quotes outside figures (such as Pahari 9x growth and 16 million Mexican orders) that are not in our outputs, so they are unsupported.
3. Baseline: its confidence scores of 85%, 80% and 75% are not calculated from any test, as the reply itself admits.
4. Baseline: it suggests a pilot that includes Tier-2 cities, but this analysis covers Tier-1 cities only.
5. Guided: the "High" confidence label for Biryani is the assistant's own judgement, not a tested result.

## Baseline versus guided
The grounding pack changed the recommendation from regional Indian, Korean and Mexican food to Biryani, South Indian and Mughlai, backed by numbers from our outputs. It also made the reply separate the one stable pick from the two conditional ones and avoid claiming cause. It did not stop the assistant from adding its own judgement, such as the "High" confidence label and a suggestion about promotions.
