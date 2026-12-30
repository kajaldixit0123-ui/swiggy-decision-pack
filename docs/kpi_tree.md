# KPI Tree

## North Star
total_monthly_orders = 480255
Arithmetic: tier1_rows x mean_monthly_orders = 1257 x 382.0644 ≈ 480255 (difference is rounding)

## Influencing metrics
| Metric | Formula or column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Listed restaurants | tier1_rows | 1257 | More listed restaurants increase total monthly orders, assuming average orders per restaurant remain similar. | Restaurant Partnerships team |
| Average orders per restaurant | mean_monthly_orders | 382.0644 | More orders per restaurant increase total monthly orders, even when the number of listed restaurants stays the same. | Growth team |
| Mid-tier share | tier_Mid / tier1_rows | 582 / 1257 = 0.4630 | A larger share of Mid-tier restaurants might increase average orders per restaurant and therefore total monthly orders, if the Part B pattern continues. | Restaurant Onboarding team |```


```

## Guardrails
| Metric | Formula | Value | How pushing orders could damage it | Owner |
|---|---|---|---|---|
| mean_rating_clean | mean_rating_clean | 4.0872 | Adding many low-quality restaurants could lower the average restaurant rating. | Restaurant Quality team |
| Chain share | chain_restaurants / tier1_rows | 245 / 1257 = 0.1949 | Adding large chains quickly could increase chain share and reduce the visibility and variety of independent local restaurants. | Restaurant Partnerships team |
| Blank-rating share | blank_rating / rows_after_dedupe | 109 / 1620 = 0.0673 | Adding many new restaurants could increase the blank-rating share, making it harder for customers to judge restaurant quality before ordering. | Customer Experience team |

## Type of analysis
This tree is descriptive because it shows what happened to monthly orders and the metrics contributing to them, using current data.

Part C adds a prescriptive recommendation by scoring cuisines and identifying the three cuisines Swiggy should invest in.
