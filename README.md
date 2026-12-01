# Kenya Staple Price Gaps: Nairobi vs Source Markets

*Retrospective portfolio project. It simulates a decision made in April 2020, using only data available up to March 2020.*

## Decision
We are sizing the Nairobi–source market price gap so that a 48-hour farm-gate bid still has room after moving the food.

## Research question
How large and stable is the Nairobi minus source-market price gap for white maize and dry beans (same unit; wholesale vs. retail kept separate)?

## Finding (gross gap, paired months)

Matching records are wholesale **90 KG** bags of **Maize (white)** and **Beans (dry)** in Nairobi, Eldoret town (Uasin Gishu), and Kisumu, January 2006–March 2020. A gap is kept only when **both towns have that crop in the same month**. Gap = Nairobi − source. These are WFP market prices, not farm-gate bids.

Rounded **gross** gaps (KES / 90 KG):

| Route | Months | Mean gap (KES) | Median | Nairobi higher | Min / Max |
|---|---:|---:|---:|---:|---|
| Eldoret maize | 169 | +300 | +308 | 56% | −800 / +1,080 |
| Eldoret beans | 169 | −623 | −525 | 23% | −3,428 / +2,407 |
| Kisumu maize | 164 | −284 | −302 | 12% | −1,236 / +1,343 |
| Kisumu beans | 164 | −776 | −800 | 9% | −3,700 / +992 |

**Call:** Eldoret maize is the only route with a positive typical gross gap, so it is the only one worth testing against costs. +300 per bag is about 3.3 KES/kg, and Nairobi was *not* higher in 44% of months, so this is a marginal route, not a bid instruction. Beans and Kisumu maize do not support a buy-upcountry, sell-in-Nairobi approach on these data.

**Trigger (next, not yet measured):** bid only when the Nairobi–Eldoret gap exceeds break-even cost per bag. Break-even is not quantified here.

### Full summary

**Detailed gap summary** (Nairobi − source market, KES per 90 kg bag, wholesale, paired months)

| Route | Average gap (KES) | Months compared | % months Nairobi higher | Max gap | Min gap | Median gap |
|---|---:|---:|---:|---:|---:|---:|
| **Eldoret** | | | | | | |
| Beans (dry) | −623.44 | 169 | 23.16% | 2,407 | −3,427.5 | −525 |
| Maize (white) | +299.61 | 169 | 55.88% | 1,080 | −800 | +308 |
| **Kisumu** | | | | | | |
| Beans (dry) | −775.76 | 164 | 9.19% | 992 | −3,700 | −800 |
| Maize (white) | −283.75 | 164 | 11.76% | 1,343 | −1,236 | −302 |

*A positive gap means Nairobi is higher than the source market. A negative gap means the source market is higher.*

Excel check of the averages: see [checks/](checks/).

### Assumptions
Haulage, loading, levies, shrinkage, and 48-hour farmer pay are **not yet quantified**. Twiga's 48-hour payment promise is a separate claim (e.g., IFC write-up), not part of this WFP file.

### Limits
- WFP figures are monthly market prices, not actual trades, not farm-gate, and not the cost of paying early.
- The 2006–2020 average mixes different price levels; year splits are still needed.
- Beans min/max values are extreme. Those months need a one-line check (data slip vs real) before the bean means are fully trusted.

## Data
WFP food prices for Kenya (`wfp_food_prices_ken.csv`): date, market, commodity, unit, wholesale/retail, KES, and USD. Source: [WFP Food Prices for Kenya on HDX](https://data.humdata.org/dataset/wfp-food-prices-for-kenya).

## Tools
Python for cleaning. Excel for a small check. R only if a stats test is needed. Tableau planned for the story.
