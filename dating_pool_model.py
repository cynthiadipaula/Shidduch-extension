"""
Dating Pool Demographics Model
==============================

A simple model showing how three demographic variables affect dating pool ratios:

1. Sex ratio at birth (~105 boys per 100 girls in most populations)
2. Population growth rate (are births increasing or decreasing year over year?)
3. Age gap (on average, how much older are men than the women they partner with?)

The key insight: when men typically date younger women, they're competing against
their own (larger or smaller) birth cohort for a different birth cohort of women.

- In a DECLINING population: earlier cohorts are larger, so there's a male surplus
- In a GROWING population: earlier cohorts are smaller, so there's a female surplus

This model was inspired by "A Mathematical Explanation of the Shidduch Crisis"
and extended to show how the same math applies (in reverse) to secular U.S. dating.

Usage:
    python dating_pool_model.py

Or import and use directly:
    from dating_pool_model import calculate_dating_pool_ratio
    result = calculate_dating_pool_ratio(sex_ratio=1.05, growth_rate=-0.02, age_gap=2.2)
"""


def calculate_dating_pool_ratio(
    sex_ratio: float = 1.05,
    growth_rate: float = -0.02,
    age_gap: float = 2.2,
) -> dict:
    """
    Calculate the ratio of men to women in each other's dating pools.

    Parameters
    ----------
    sex_ratio : float
        Boys born per girl. Default 1.05 (105 boys per 100 girls).
        The U.S. has consistently been between 1.046 and 1.059 since 1940.

    growth_rate : float
        Annual change in number of births.
        -0.02 means births decline 2% per year (recent U.S. trend).
        +0.05 would mean 5% growth (like some Orthodox communities).

    age_gap : float
        Average years men are older than the women they partner with.
        U.S. average is about 2.2 years (down from 4.9 years in 1880).

    Returns
    -------
    dict with:
        - men_per_100_women: ratio in the dating pool
        - pct_pool_male: what percentage of the dating pool is male
        - pct_men_unmatched: % of men who can't find a partner (if male surplus)
        - pct_women_unmatched: % of women who can't find a partner (if female surplus)
        - surplus: which gender has more people than potential partners
    """
    # Normalize to 100 women in their birth cohort
    women_in_cohort = 100

    # The men these women will date were born `age_gap` years EARLIER.
    #
    # If population is declining (growth_rate < 0):
    #   Earlier years had MORE births → men's cohort is LARGER
    #
    # If population is growing (growth_rate > 0):
    #   Earlier years had FEWER births → men's cohort is SMALLER
    #
    # The relationship: earlier_cohort = later_cohort / (1 + growth_rate)^years_apart

    growth_factor = (1 + growth_rate) ** age_gap
    men_birth_cohort_size = women_in_cohort / growth_factor

    # Apply sex ratio to get number of men
    men_in_dating_pool = men_birth_cohort_size * sex_ratio

    # Calculate outcomes
    men_per_100_women = men_in_dating_pool
    pct_pool_male = (men_in_dating_pool / (men_in_dating_pool + women_in_cohort)) * 100

    if men_in_dating_pool > women_in_cohort:
        surplus = "male"
        excess = men_in_dating_pool - women_in_cohort
        pct_men_unmatched = (excess / men_in_dating_pool) * 100
        pct_women_unmatched = 0.0
    else:
        surplus = "female"
        excess = women_in_cohort - men_in_dating_pool
        pct_women_unmatched = (excess / women_in_cohort) * 100
        pct_men_unmatched = 0.0

    return {
        "men_per_100_women": round(men_per_100_women, 1),
        "pct_pool_male": round(pct_pool_male, 1),
        "pct_men_unmatched": round(pct_men_unmatched, 1),
        "pct_women_unmatched": round(pct_women_unmatched, 1),
        "surplus": surplus,
    }


def print_scenario(name: str, sex_ratio: float, growth_rate: float, age_gap: float):
    """Print results for a scenario in readable format."""
    result = calculate_dating_pool_ratio(sex_ratio, growth_rate, age_gap)

    print(f"\n{name}")
    print("-" * len(name))
    print(f"  Sex ratio at birth: {sex_ratio:.2f} ({sex_ratio*100:.0f} boys per 100 girls)")
    print(f"  Birth rate trend:   {growth_rate*100:+.1f}% per year")
    print(f"  Age gap:            {age_gap:.1f} years (men older)")
    print()
    print(f"  Result: {result['men_per_100_women']} men per 100 women in the dating pool")
    print(f"          Pool is {result['pct_pool_male']}% male")

    if result["surplus"] == "male":
        print(f"          {result['pct_men_unmatched']}% of men have no potential match")
    else:
        print(f"          {result['pct_women_unmatched']}% of women have no potential match")

    return result


def main():
    print("=" * 65)
    print("DATING POOL DEMOGRAPHICS: How Three Numbers Shape the Market")
    print("=" * 65)

    print("\n\n*** SCENARIO 1: Sex ratio only (no population change, no age gap) ***")
    print_scenario(
        "Baseline: just the biological sex ratio",
        sex_ratio=1.05,
        growth_rate=0.0,
        age_gap=0.0,
    )

    print("\n\n*** SCENARIO 2: Add age gap, but population is stable ***")
    print_scenario(
        "Stable population with typical age gap",
        sex_ratio=1.05,
        growth_rate=0.0,
        age_gap=2.2,
    )

    print("\n\n*** SCENARIO 3: Current U.S. conditions ***")
    print_scenario(
        "U.S. reality: declining births + age gap",
        sex_ratio=1.05,
        growth_rate=-0.02,
        age_gap=2.2,
    )

    print("\n\n*** SCENARIO 4: Growing population (like Orthodox communities) ***")
    print_scenario(
        "Shidduch crisis conditions: growing population + larger age gap",
        sex_ratio=1.05,
        growth_rate=0.05,
        age_gap=3.0,
    )

    print("\n\n*** SCENARIO 5: What if men dated older women? ***")
    print_scenario(
        "Hypothetical: women 2 years older than male partners",
        sex_ratio=1.05,
        growth_rate=-0.02,
        age_gap=-2.0,
    )

    print("\n")
    print("=" * 65)
    print("KEY INSIGHT")
    print("=" * 65)
    print("""
The same formula produces opposite outcomes depending on population growth:

  * DECLINING population + men dating younger = MALE surplus
    (Men come from earlier, larger cohorts)

  * GROWING population + men dating younger = FEMALE surplus
    (Men come from earlier, smaller cohorts)

The "shidduch crisis" (female surplus in Orthodox communities) and the
"male surplus" in secular U.S. dating are the same math, just with
different inputs.
""")

    print("=" * 65)
    print("SENSITIVITY: How much does each variable matter?")
    print("=" * 65)

    print("\nVarying GROWTH RATE (sex ratio=1.05, age gap=2.2 years):")
    print("-" * 55)
    for rate in [0.05, 0.02, 0.00, -0.02, -0.05]:
        r = calculate_dating_pool_ratio(1.05, rate, 2.2)
        trend = "growing" if rate > 0 else "declining" if rate < 0 else "stable"
        print(f"  {rate*100:+.0f}% ({trend:>9}):  {r['men_per_100_women']:5.1f} men per 100 women")

    print("\nVarying AGE GAP (sex ratio=1.05, growth rate=-2%):")
    print("-" * 55)
    for gap in [0, 1, 2, 3, 4, 5]:
        r = calculate_dating_pool_ratio(1.05, -0.02, gap)
        print(f"  {gap} year gap:        {r['men_per_100_women']:5.1f} men per 100 women")

    print()


if __name__ == "__main__":
    main()
