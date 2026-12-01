## Decision
We are sizing the Nairobi–source market price gap so that a 48-hour farm-gate bid still has room after moving the food.

## Research question
How large and stable is the Nairobi minus source-market price gap for white maize and dry beans (same unit; wholesale vs. retail kept separate)?

## Finding (gross gap, paired months)

Matching records are wholesale **90 KG** bags of **Maize (white)** and **Beans (dry)** in Nairobi, Eldoret town (Uasin Gishu), and Kisumu, January 2006–March 2020. A gap is kept only when **both towns have that crop in the same month**. Gap = Nairobi − source. These are WFP market prices, not farm-gate bids.

Rounded **gross** gaps (KES / 90 KG):
- Eldoret maize **+300** (169 months; median +308; Nairobi higher **56%** of months; min −800, max +1080)
- Eldoret beans **−623** (169 months; median −525; Nairobi higher **23%**; min −3428, max +2407)
- Kisumu maize **−284** (164 months; median −302; Nairobi higher **12%**; min −1236, max +1343)
- Kisumu beans **−776** (164 months; median −800; Nairobi higher **9%**; min −3700, max +992)

**Call:** Eldoret maize is the only route with a positive typical gross gap, so it is the only one worth testing against costs. +300 per bag is about 3.3 KES/kg, and Nairobi was *not* higher in 44% of months; so this is a marginal route, not a bid instruction.

**Trigger (next, not yet measured):** bid only when the Nairobi–Eldoret gap exceeds break-even cost per bag. Break-even is not quantified here.

### Assumptions
Haulage, loading, levies, shrinkage, and 48-hour farmer pay are **not yet quantified**. Twiga’s 48-hour payment promise is a separate claim (e.g., IFC write-up), not part of this WFP file.

### Limits
WFP figures are monthly market prices, not actual trades, not farm-gate, and not the cost of paying early. The 2006–2020 average also mixes different price levels; year splits are still needed. Beans min/max are extreme; those months need a one-line check (slip vs real) before trusting the bean means.

## Data
WFP food prices for Kenya (wfp_food_prices_ken.csv): date, market, commodity, unit, wholesale/retail, KES, and USD.

## Tools
Python for cleaning. Excel for a small check. R only if we need a stats test. Tableau last for the story.
