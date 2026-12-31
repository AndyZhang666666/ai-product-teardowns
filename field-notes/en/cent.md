# One cent per order. Which order?

[Open the receipt](https://andyzhang666666.github.io/bundle-lab/simulate/?v=1&sample=cola-rice&adoption=0.25&discount=0.12&lang=en) · [中文](../cent.md) · December 2026 · Simulated orders

Keep the cola and chicken rice bundle at 12% off. Assume 25% of people missing an item would complete the bundle. The model leaves ¥0.44 of incremental gross profit per 100 covered orders.

Someone mentions another ¥0.01 per order. I want the line of the contract that defines “order.”

| Billing unit | Example | Remaining |
|---|---:|---:|
| All covered orders | 100 × ¥0.01 | −¥0.56 |
| Redeemed orders only | Assume 40 × ¥0.01 | +¥0.04 |

The simulator uses the first row. I made up 40 to isolate a billing ambiguity. Actual settlement would require unrounded margin, the redemption count and the contract.

## The table next door

Restore the default adoption assumption of 12% and compare discounts of 6% and 8%. Incremental gross profit drops from +¥13.44 to −¥7.54. Of the ¥20.98 difference, ¥15.93 goes to people who would have bought both items anyway. The other ¥5.05 comes from thinner margins on new purchases.

Count who added a cola and you can miss the next table. They order it every time. They took the coupon too.

I care about the receipt after it leaves the simulator. The planner remembers toggling an extra charge. A colleague gets a file. Put the initial result, the fee basis and the revised result together so they can catch a disagreement before issuing coupons.

A larger discount could bring in more purchases. I’d test that only after fixing both denominators. Everyone completing a bundle in the coupon group cannot count as incremental.

[Change discounts](https://andyzhang666666.github.io/bundle-lab/simulate/?lang=en) · [Assumptions](https://github.com/AndyZhang666666/bundle-lab/blob/4499344ea93debe16a864af55d0ff93522f4caf3/docs/ASSUMPTIONS.md) · [Export change](https://github.com/AndyZhang666666/bundle-lab/pull/12) · [All notes](../../README.en.md)
