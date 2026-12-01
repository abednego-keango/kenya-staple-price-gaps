## Decision
We are sizing the Nairobi–source market price gap so that a 48-hour farm-gate bid still has room after moving the food.

## Research question
How large and stable is the Nairobi minus source-market price gap for white maize and dry beans (same unit; wholesale vs. retail kept separate)?

## Finding (gross gap, paired months)

Matching records are wholesale **90 KG** bags of **Maize (white)** and **Beans (dry)** in Nairobi, Eldoret town (Uasin Gishu), and Kisumu, January 2006–March 2020. A gap is kept only when **both towns have that crop in the same month**. Gap = Nairobi − source.

Rounded **gross** gaps (KES / 90 KG):
- Eldoret maize **+300** (169 months; median +308; Nairobi higher **56%** of months; min −800, max +1080)
- Eldoret beans **−623** (169 months; median −525; Nairobi higher **23%**; min −3428, max +2407)
- Kisumu maize **−284** (164 months; median −302; Nairobi higher **12%**; min −1236, max +1343)
- Kisumu beans **−776** (164 months; median −800; Nairobi higher **9%**; min −3700, max +992)

**Call:** bid Eldoret white maize when Nairobi sits about +300; do not bid beans or Kisumu maize on a city-markup story.

### Assumptions (not in the gap)
These costs still come out of a positive gap: haulage, loading/handling, market levies, shrinkage, and the financing cost of paying farmers in 48 hours. Sources to cite: WFP VAM Kenya prices (this file); typical Kenya cereal haulage/levy notes from NCPB / county cess practice; 48-hour pay from Twiga’s published farmer-payment claim. This sizes the **gross** gap, not net profit.

## Data
WFP food prices for Kenya (wfp_food_prices_ken.csv): date, market, commodity, unit, wholesale/retail, KES, and USD.

## Tools
Python for cleaning. Excel for a small check. R only if we need a stats test. Tableau last for the story.
