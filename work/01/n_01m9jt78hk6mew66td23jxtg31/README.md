# Chicago's speed-camera contract was bid once in 2013 for 5 years and $67M; it now runs to 2030 at $142.5M with no new bid

Chicago's Department of Transportation picked American Traffic Solutions, Inc. in 2013 to run its speed cameras for five years (2013–2018) for $67 million. The city's own contract records show seven later changes that stretched it to 2030-12-31 and raised it to $142.5 million, and no new competition for the work since 2013. The red-light-camera contract chosen the same year (five years, $44.1M) has also been extended, now to 2027-12-30, under a second purchase order after the vendor was sold. Before 2013, the city ran a new red-light-camera competition about every five years (2004, 2008, 2013).

![Bid term vs. extensions](chart.svg)

## What we found

**Speed cameras: Chicago Department of Transportation, PO 28009, specification 105615, vendor AMERICAN TRAFFIC SOLUTIONS, INC.**
Awarded through a request for proposals (RFP), approved 2013-07-15, for 2013-06-28 to 2018-06-27, at $67,000,000.

| Revision | Approved | New end date | Money added |
|---|---|---|---|
| 0 (award) | 2013-07-15 | 2018-06-27 | $67,000,000 |
| 1 | 2018-04-12 | 2020-06-27 | $0 |
| 2 | 2020-01-31 | 2022-06-27 | $0 |
| 3 | 2022-01-13 | 2024-06-27 | $0 |
| 4 | 2024-04-19 | 2024-06-27 | $8,000,000 |
| 5 | 2024-06-10 | 2025-12-31 | $0 |
| 6 | 2024-10-28 | 2025-12-31 | $13,000,000 |
| 7 | 2025-07-08 | **2030-12-31** | **$54,466,360** |
| **Total** | | | **$142,466,360** (2.1× the award) |

City payment records list $91,198,418.65 paid to this vendor on PO 28009 from 2014 through 2026; $60,587,060.13 of that was paid in 2019 or later, after the term that was competed ended. Revision 7 alone added 5 more years and $54.5M, which is 81% of the original award.

**Red-light cameras: specification 114026, PO 28635 then PO 278847.**
PO 28635 went to XEROX STATE & LOCAL SOLUTIONS, INC. by RFP, approved 2013-10-25, for 2013-10-24 to 2018-10-23, at $44,100,000. Revisions 2–5 (2018-09-26 to 2024-03-15) pushed it to 2024-10-23 and to $91,100,000 total; the vendor name changes to CONDUENT STATE & LOCAL SOLUTIONS INC from revision 3. On 2024-08-28 the remaining $4,784,930.30 was moved to new PO 278847 for MODAXO TRAFFIC MANAGEMENT USA INC ("TRANSFER FROM PO # 28635", same specification 114026). Revisions there (2024-10-21, 2025-02-05, 2026-07-06) extended it to 2027-12-30 and added $22,771,909.10. Authorized across both POs, not double-counting the transfer: $113,871,909.10, 2.6× the 2013 award. Payments: $97,301,619.03 (2014–2026).

**No newer competition.** The Contracts dataset's red-light, speed-enforcement and automated-enforcement contracts show new awards in 2004 (PO 3220, RFP), 2008 (PO 16396, RFP), and 2013 (POs 28009 and 28635, RFP). After 2013 the only new PO is 278847, which is a transfer, not a new competition.

The record leaves blank: why each extension was granted, whether the 2013 contracts had renewal options and how many, and whether City Council voted on any extension. Revision 1 of PO 28635 and revision 3 of PO 278847 are missing from the public dataset.

## What it might suggest

Chicago buys large services through competition (bids or RFPs) so the price and the vendor are tested against others. A 5-year deal stretched to 17.5 years (speed) and 14 years (red-light) means the city has not tested price or vendor for this work since 2013, while the dollar amount more than doubled. Illinois law (720 ILCS 5/33E-9) requires a written finding for any contract change that adds money or time, that the change was not foreseeable when the contract was signed, or is needed and within the scope of the contract. An extension that more than doubles the term and adds $54.5M at once is the kind of change that finding is meant to cover. Whether those written findings exist is not in the public data.

## Innocent explanations and what we checked

- **Renewal options built into the 2013 contract.** Revisions 1–3 of PO 28009 each add exactly two years with $0, which looks like pre-planned options. Even so, three 2-year options end in 2024. Revisions 5 and 7 go to 2030, six more years. The contract PDFs are linked from the dataset (city eSMART viewer) but could not be pinned; this is unresolved.
- **A new competition won by the same vendor, filed under the old PO number.** Every revision of PO 28009 keeps procurement type "RFP" and specification 105615 from 2013. We searched the whole Contracts dataset for red-light, speed-enforcement and automated-enforcement contracts and found no award after 2013 other than the transfer PO 278847.
- **More cameras means more money.** The program grew (yearly payments on PO 28009 rose from about $3.8M in 2014 to about $9.4M in 2025). That explains bigger dollars, but not why the work was never put out for competition again.
- **The vendor was bought (Xerox → Conduent → Modaxo).** This explains the new red-light PO number, which is labeled a transfer; it is a change of owner, not a new competition.
- **City Council approved the extensions.** Possible, and it would answer the approval question, but not the competition question. Council votes are not in the Contracts dataset; unresolved.

## Exact evidence

All sources are City of Chicago open data (Socrata), pinned on 2026-12-11:

| SHA-256 | Query |
|---|---|
| `c33e1cc98a7d0e380b924acb3aaf5ba4c50849668ad9651b03075bda8b163b21` | https://data.cityofchicago.org/resource/rsxa-ify5.json?purchase_order_contract_number=28009&$order=revision_number&$limit=1000 |
| `d3a004172e5c5c86036257d53c1079623f055a348aa4e63f32a03d574151d4c1` | https://data.cityofchicago.org/resource/s4vu-giwb.json?contract_number=28009&$order=voucher_number,check_date,amount&$limit=5000 |
| `be7700358f095730d4d5e48030ed377284efc0f657ec328577ba3cbadaa3162d` | https://data.cityofchicago.org/resource/rsxa-ify5.json?specification_number=114026&$order=purchase_order_contract_number,revision_number&$limit=1000 |
| `07c19a2abc7a24f2dc1f92480fe3e3c642a9b9cfaa550eb93af72cc41a2d8655` | https://data.cityofchicago.org/resource/s4vu-giwb.json?$where=contract_number in('28635','278847')&$order=voucher_number,check_date,amount&$limit=5000 |
| `eed711a0767fc4278f012bac11de85bf24cea7025500c307b71db7638e692094` | https://data.cityofchicago.org/resource/rsxa-ify5.json?$where=upper(purchase_order_description) like '%RED LIGHT%' OR upper(purchase_order_description) like '%SPEED ENFORCEMENT%' OR upper(purchase_order_description) like '%AUTOMATED ENFORCEMENT%'&$order=approval_date,purchase_order_contract_number,revision_number&$limit=1000 |

To check it yourself: open the first link, add up `award_amount` across all revisions ($142,466,360) and read the `end_date` on revision 7 (2030-12-31). Open the second and add up `amount` ($91,198,418.65). `run.py` does the same offline and writes `result.json`, `revisions.csv` (every revision), `payments_by_year.csv` and `chart.svg`.

Datasets: Contracts (rsxa-ify5) and Payments (s4vu-giwb). Payment rows before about 2024 are yearly totals, so `check_date` is sometimes only a year. No individual people are named; all parties are companies and a city department.
