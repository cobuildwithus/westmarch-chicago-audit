# O'Hare shuttle-bus contract bid for 10 years and $46M ran 18.5 years and paid $207M without a new bid

Chicago's Department of Aviation hired DELAWARE CARS/T.R. HARMSEN CORP. J.V. in 2007, after a competitive bid, to run shuttle buses at O'Hare for 10 years (April 2008 to April 2018) for $46.2 million. Instead of putting the work out to bid again when that term ended, the city extended the same contract seven times, to October 2026, and raised its value to $207.3 million, about 4.5 times the bid. City payment records show $207.2 million actually paid to this company on this contract, most of it ($152.2 million) from 2019 on. Midway Airport's shuttle work, by contrast, was re-bid and awarded as a new contract in 2022.

![Paid per year](chart.svg)

## What we found

- **Contract:** purchase order (PO) **15304**, specification **50537A**, Chicago Department of Aviation, "Shuttle bus services at Chicago O'Hare International Airport". Procurement type in the record: **BID**.
- **Company:** DELAWARE CARS/T.R. HARMSEN CORP. J.V. (a joint venture of two companies).
- **Original award:** approved 2007-08-27, term 2008-04-19 to **2018-04-18**, **$46,216,934**.
- **Term extensions after the original end date** (from the city's Contracts dataset):

| Revision | Approved | New end date | Money added |
|---|---|---|---|
| 19 | 2017-11-21 | 2019-04-18 | $2,800,000 |
| 23 | 2019-04-18 | 2020-04-18 | $10,516,992 |
| 25 | 2020-03-05 | 2020-10-16 | $18,000,000 |
| 27 | 2020-10-16 | 2021-10-16 | $21,500,000 |
| 31 | 2021-10-14 | 2023-10-16 | $40,000,000 |
| 36 | 2023-11-02 | 2025-10-16 | $40,200,000 |
| 38 | 2026-03-25 | 2026-10-16 | $6,300,548.70 |

  Other revisions in the same period added money without changing the end date (largest: revision 20 on 2018-08-21, $16,033,361.60). All 19 revisions are listed in `revisions.csv`.
- **Totals:** $207,321,815.10 authorized across 19 revisions; revisions dated after the original term ended added $160,530,691.
- **Money actually paid:** 96 payment records for contract 15304, all to the same joint venture, totaling **$207,172,602.10**. Paid 2008–2017 (original term): $43,124,181.92 (about $4.3M a year). Paid 2019–2026: $152,162,417.39 (about $19M a year). Year by year in `payments_by_year.csv`.
- **No replacement contract on record:** among all Aviation contracts whose description mentions "shuttle", no new O'Hare shuttle-service contract has been awarded since 2008. Midway's shuttle contract (PO 24782, awarded 2011) was replaced by a newly awarded contract, PO 194124 (specification 1213294, approved 2022-09-02, $85,176,000 through 2033).
- **What the records leave blank:** the Contracts dataset does not say why each extension was granted, whether it was an option written into the original contract, or whether City Council approved it. The linked contract documents sit behind the city's document viewer, which needs a web browser and could not be pinned.

## What it might suggest

Illinois law requires cities over 500,000 people to award purchases over $10,000 through competitive bidding (Illinois Municipal Purchasing Act, 65 ILCS 5/8-10-3). Any change order that adds $10,000 or more, or 30 days or more, needs a written finding that the change was not foreseeable, is germane to the original contract, or is in the city's best interest (720 ILCS 5/33E-9). A 10-year bid contract that is kept alive for another 8.5 years, with more than three times its original value added, means $160 million of shuttle work has gone to one company without a fresh competition. Residents cannot tell from the public record whether the required written findings exist.

## Innocent explanations and what we checked

1. **Renewal options in the original contract.** Many city contracts include optional extra years. The first extension (revision 19) added one year, which fits a typical option, but seven back-to-back extensions spanning 8.5 years and $160 million go well past a normal option. *Unresolved:* the original contract text could not be pinned.
2. **The airport train was shut down for its expansion and buses filled in.** O'Hare's airport transit system was out of service for an expansion project around 2019–2021, which plausibly explains the jump in bus spending in those years. It does not explain the extensions approved in 2021, 2023 and 2026, or why payments stayed near $19–20M a year in 2022–2025 after the train reopened.
3. **A new contract is being bid.** We searched every Aviation contract mentioning "shuttle" and every new Aviation contract since 2016 mentioning buses, transit, ground transportation or parking. None replaces this service at O'Hare. The parking-management contracts (PO 174908, PO 328281) cover "parking facilities and ground transportation", but PO 15304 kept receiving new money after they were awarded, so they did not absorb the shuttle work. A solicitation in progress but not yet awarded would not appear in this dataset.
4. **Data glitch or one payment split into many.** Authorized total ($207.3M) and paid total ($207.2M) match within 0.1%, and every payment row names the same company and contract, so the amounts are real payments, not a recorded-ceiling error.
5. **Council approval.** Extensions approved by City Council would still be a lawful path. *Unresolved:* council approval is not in these datasets.

## Exact evidence

All sources are pinned in `inputs.lock` and replayed offline by `run.py`.

| Source (City of Chicago open data) | SHA-256 |
|---|---|
| Contracts, all revisions of PO 15304: `https://data.cityofchicago.org/resource/rsxa-ify5.json?purchase_order_contract_number=15304&$order=revision_number&$limit=1000` | `207c3b7bf108e5e69036dc50a56d72b4f7a935f5576271bfd3c7dfad5c863723` |
| Payments on contract 15304: `https://data.cityofchicago.org/resource/s4vu-giwb.json?contract_number=15304&$order=voucher_number,check_date,amount&$limit=5000` | `2f1f09903fcad5d7a16d6eda76ec8a44d82c01a5e9b0c0cfeea85f33d2009ce4` |
| All Aviation contracts mentioning "shuttle": `https://data.cityofchicago.org/resource/rsxa-ify5.json?$where=department='CHICAGO DEPARTMENT OF AVIATION' AND upper(purchase_order_description) like '%25SHUTTLE%25'&$order=purchase_order_contract_number,revision_number&$limit=1000` | `ca5752f094fc24cb49bfd7e482aa02a774fe5ab8174f39997fc69632714f73ec` |

Pinned 2026-12-11.

**To reproduce by hand:** open the first URL and add up `award_amount` across all rows ($207,321,815.10); revision 0 shows $46,216,934 ending 2018-04-18 and the last row shows the end date 2026-10-16. Open the second URL and add up `amount` ($207,172,602.10).

**Outputs:** `result.json` (all figures), `revisions.csv`, `payments_by_year.csv`, `chart.svg`.

No individual people are named; only the contracting company, the city department and public record IDs appear.

**Cheapest independent test:** a records request to the Department of Procurement Services for the written change-order determinations (720 ILCS 5/33E-9) behind revisions 19–38 of PO 15304, and for any pending O'Hare shuttle-bus solicitation.
