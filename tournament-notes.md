# Tournament notes — Turn $25 Into More in 7 Days: One Line

Judge criteria (in order): (1) lawful step-by-step route that actually turns $25 into more in 7 days, (2) concreteness — what is bought/made/sold/offered, rough price, $25 split, (3) plausible numbers for a week (real fees/rates/demand) + checkable target, (4) first step within a day + fallback if it does not pay, (5) compression, no filler. Wordplay alone does not count.

## Candidates (8 routes)

- A. Window wash service: $14 kit (squeegee, bucket, soap) + $11 flyers; knock doors, $30 ground-floor wash; fallback price cut + bin-scrub add-on.
- B. Thrift flip: $25 on used calculators/textbooks at $3–$5, list on eBay/FB Marketplace at $15–$25; fallback price drop.
- C. Car interior detail: $18 supplies + $7 flyers; $45/car detail; fallback $30 basic vacuum/wipe.
- D. Trash-bin scrub: $10 brush/degreaser/nozzle + $15 flyers; $20/bin; fallback bundle 2 bins $30.
- E. Resume rewrite gig: $25 boosted listing/ads; $25/resume on Fiverr/local groups; fallback $15 student version.
- F. Bake sale: $25 ingredients, sell cookies/brownies $3 each at busy corner; fallback discount bundles.
- G. Furniture flip: free/cheap curb furniture + $25 paint/sandpaper, resell $60–$100; fallback lower price / free haul.
- H. Digital template: $25 ads for a Notion budget template at $9; fallback free sample + lower price.

## Head-to-head (mock judge, criteria in order)

- F vs A: F loses on (1) lawful route — cottage-food permits vary and a corner stand may need permission; A needs no permit for door-knocking in most places and is same-day cash. A wins.
- H vs E: both need strangers online to buy within days; H loses on (3) — template sales in 7 days from $25 ads are speculative, no checkable demand. E has clearer demand but platform payout delays hurt (1) "within 7 days". E advances narrowly.
- B vs G: G loses on (4) — finding, hauling, sanding, painting and drying furniture rarely fits day-1 start + sale in a week, and needs transport/space. B can list day 1. B wins.
- C vs D: C needs a vacuum/extension access the stranger may not have and $45 is a harder doorstep yes; D is cheaper per yes but $20/bin needs many yeses and bin demand is niche. C wins on (3) ticket size, D on (4) ease — C advances by a hair.
- Semifinal B vs A: B loses on (3)/(4) — thrift stock at $3–$5 that reliably resells at $15–$25 within 7 days is hit-or-miss, eBay fees (~13%) + shipping eat margin and payout may land after day 7. A is same-day cash, no fees, no inventory risk. A wins.
- Semifinal C vs E: E loses on (1) — Fiverr-style payout clearing can exceed the week and a new seller with no reviews may get zero orders. C is direct cash. C wins.
- Final A vs C: both start day 1, both name split/price/target/fallback. A wins on (1)/(3): ground-floor windows need only the $14 kit (no vacuum, no power access), 30-min job makes 5 jobs in 5 days physically plausible, and $30 is an easier doorstep yes than $45. C also risks weather/interior condition disputes. A wins.

## Winner: A (window wash), tightened for compression

Revision path in main.py: v1 car-detail draft (C, wordy, no fallback timing) → v2 window-wash (A, added day-2 fallback trigger) → v3 final (added 30-min job time for plausibility, cut filler, kept split + price + $150 target + fallback).
