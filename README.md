Germany's 10-year bond yield reached 3.69% on 28 September 2026, the highest since April 2011. In March 2020 it was 0.85% below zero: lenders were paying Germany to hold their money. This dataset has the yields on German government bonds of 1 to 30 years, for every working day since August 1997 and every month since September 1972.

## What stands out

- **Yields have eased a little since.** On 23 December 2026 the 10-year yield was 3.32%. A year earlier it was 3%, and at the end of 2021 it was still below zero.
- **Long bonds pay the most.** The 30-year yield passed 4% at the end of September 2026, for the first time since April 2011.
- **The 10-year yield was below zero on 802 working days** between June 2016 and March 2022.
- **History puts 3.7% in its place.** The monthly figure was 11.3% in July 1974 and 9.2% in September 1990.

## Why it matters

German government bonds, known as Bunds, are seen as the safest in the euro area. Other euro area countries' borrowing costs are usually quoted as a gap over them. A bond's yield is what a buyer earns a year by paying today's price and holding it until it is repaid. When bond prices fall, yields rise.

## Data

- `data/daily.csv`: one row per working day, one column per maturity.
- `data/monthly.csv`: one row per month, for the longer view. Each figure is for the end of the month, not an average.

## Caveats

- **These are calculated yields, not those of one traded bond.** The Bundesbank fits a smooth curve to the market prices of German federal bonds and shorter notes (Bobls and Schätze). It reads off the yield of a bond of exactly 1, 2 or 10 years that pays all its interest at the end. The yield of the 10-year bond traders quote was a little lower in 2026: 3.64% on 28 September, against 3.69% here.
- **Peaks within a day can be higher.** There is one figure per day.
- **Not adjusted for inflation**, so 11% in 1974 and 3.7% now are not directly comparable.
- **Long maturities start later.** The 30-year begins in 2000; in the monthly file the 15 and 20-year begin in 1986.
- **Before 1999 the bonds were in Deutsche Marks**, and before October 1990 they were West Germany's.

## Source and licence

Source: Deutsche Bundesbank, [Term structure of interest rates on listed Federal securities](https://www.bundesbank.de/en/statistics/money-and-capital-markets/interest-rates-and-yields/term-structure-of-interest-rates), retrieved 26 December 2026. The [Bundesbank's terms](https://www.bundesbank.de/en/homepage/user-information/terms-of-use-642972?index=6) let anyone reuse its statistics free of charge, commercially too, if the source is quoted and the figures are not modified. We chose nine maturities and put them in columns; every figure is as published. CC BY 4.0 covers our compilation only.

See also [euro area yield curve](https://datahub.io/core/euro-area-yield-curve), [US Treasury yields](https://datahub.io/core/us-treasury-yield-curve) and [Japanese government bond yields](https://datahub.io/core/japan-government-bond-yields).

## Upkeep

Updated daily, Monday to Friday: a job fetches the Bundesbank's figures and checks them before publishing. Figures quoted here and in the chart text are as of 23 December 2026.
