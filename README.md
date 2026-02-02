# Dating Pool Demographics Model

A simple Python model showing how three demographic variables affect dating pool ratios.

## The idea

When men typically partner with younger women, they're not competing against men their own age for women their own age. They're competing against their entire birth cohort for a *different* birth cohort of women.

In a **declining** population, earlier birth cohorts are larger. So 30-year-old men (born when births were higher) compete for 28-year-old women (born when births were lower). Result: male surplus.

In a **growing** population, it flips. Earlier cohorts are smaller. Result: female surplus.

This is the same math behind the ["shidduch crisis"](https://www.aish.com/jw/s/A-Mathematical-Explanation-of-the-Shidduch-Crisis.html) in Orthodox Jewish communities, just with opposite inputs.

## The three variables

1. **Sex ratio at birth**: ~105 boys per 100 girls (biological constant)
2. **Population growth rate**: Are births increasing or decreasing year-over-year?
3. **Age gap**: On average, how much older are men than the women they partner with?

## Usage

Run directly:
```bash
python dating_pool_model.py
```

Or import the function:
```python
from dating_pool_model import calculate_dating_pool_ratio

# U.S. conditions: 2% birth decline, 2.2 year age gap
result = calculate_dating_pool_ratio(
    sex_ratio=1.05,
    growth_rate=-0.02,
    age_gap=2.2
)

print(result)
# {'men_per_100_women': 109.8, 'pct_pool_male': 52.3,
#  'pct_men_unmatched': 8.9, 'pct_women_unmatched': 0.0,
#  'surplus': 'male'}
```

## Example output

```
DATING POOL DEMOGRAPHICS: How Three Numbers Shape the Market
=================================================================

U.S. reality: declining births + age gap
----------------------------------------
  Sex ratio at birth: 1.05 (105 boys per 100 girls)
  Birth rate trend:   -2.0% per year
  Age gap:            2.2 years (men older)

  Result: 109.8 men per 100 women in the dating pool
          Pool is 52.3% male
          8.9% of men have no potential match
```

## What this model doesn't capture

This is a simplified model. It doesn't account for:
- Immigration (which affects cohort sizes in complex ways)
- Regional variation (cities vs. rural areas have different ratios)
- Who's actually looking for a partner vs. happily single
- Non-heterosexual relationships
- The full distribution of age gaps (just uses the average)

The model predicts the *gap* between male and female singleness rates, not the absolute level of singleness.

## Sources

- CDC: [Sex ratio at birth, 1940-2002](https://www.cdc.gov/nchs/data/nvsr/nvsr53/nvsr53_20.pdf)
- CDC: [Birth rate trends](https://www.cdc.gov/nchs/products/databriefs/db507.htm)
- Pew Research: [Age gaps in married couples](https://www.pewresearch.org/short-reads/2024/08/15/a-growing-share-of-us-husbands-and-wives-are-roughly-the-same-age/)
- Original shidduch crisis model: [A Mathematical Explanation of the Shidduch Crisis](https://www.aish.com/jw/s/A-Mathematical-Explanation-of-the-Shidduch-Crisis.html)
