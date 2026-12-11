# Water Department's sewer-debris hauling contract bid at $16.8M has grown to $104.2M without its end date changing

Chicago's Department of Water Management hired MOUNT TRANSIT INC in 2022 to haul sewer and catch-basin debris, after a competitive bid, for $16,828,000 over five years. Since then the city has added $87,393,800 through five modifications, so the contract now allows $104,221,800, about 6.2 times the bid. The end date never moved (still 31 July 2027), so this is more money for the same period, not an extension. The same company held the previous contract for the same work and was paid at about $2.9 million a year; the new contract is now authorized at about $27.6 million a year.

## What we found

- **Company:** MOUNT TRANSIT INC
- **City department:** Department of Water Management
- **Contract:** purchase order (PO) 194860, specification 396370A, "Re-Bid Hauling of Sewer Debris (Special Waste), Catch Basin Debris (Special Waste), and General Construction Debris (Non-Special Waste)". Procurement type: BID.
- **Term:** 1 Aug 2022 to 31 Jul 2027. Every revision in the city ledger shows the same end date.

| Revision | Approved | Added | Running total |
|---|---|---:|---:|
| 0 (bid award) | 2022-08-05 | $16,828,000 | $16,828,000 |
| 1 | 2023-09-21 | $0 | $16,828,000 |
| 2 | 2024-02-20 | $8,414,000 | $25,242,000 |
| 3 | 2024-07-31 | $24,000,000 | $49,242,000 |
| 4 | not in public dataset | — | — |
| 5 | 2025-10-23 | $11,179,800 | $60,421,800 |
| 6 | 2026-05-13 | $43,800,000 | **$104,221,800** |

**Previous contract for the same work:** PO 28455 (specification 95288, also MOUNT TRANSIT INC, also BID). From 2 Aug 2013 to 28 Jul 2022 it was authorized $26,355,689 in total, about $2.93 million a year. The 2022 bid ($16.8M over five years, about $3.4M a year) matched that history. The money added since 2024 does not.

**Blank in the record:** revision 4 is missing from the public dataset; the ledger gives no reason for any modification.

## What it might suggest

Most of the money on this contract was never part of the competitive bid. A bid sets the price on the expected amount of work; adding five times that amount later lets most of the spending skip competition. Illinois' change-order law (720 ILCS 5/33E-9) treats a change order that adds $10,000 or more as a violation unless the approving official signs a written finding that the change was not foreseeable when the contract was signed, is germane to the original contract, or is in the city's best interest. Residents can ask the Department of Procurement Services for those written findings for revisions 2, 3, 5 and 6 of PO 194860, and for the missing revision 4.

## Innocent explanations and what we checked

- **It's a term extension.** Ruled out: the end date is 2027-07-31 in every revision; no extra years were added.
- **The contract is just priced at the old rate and the work grew.** Possible, not ruled out. This is a pay-per-load contract, so more debris means more pay. The question is why the volume jumped about 9x versus nine years of steady history under the same company. A big new city program (for example lead service line replacement or sewer work producing construction debris) could explain it; the ledger does not say.
- **Work from another vendor's contract was moved here.** We searched the same contracts dataset for every other Water Management "hauling", "debris", "special waste" and "sludge" contract since 2019. None ended or shrank around 2024 in a way that would explain $87M moving to this PO. The debris-recycling contracts under specification 338124 are separate and still running.
- **The ledger double-counts.** The city's Contracts dataset lists each revision's added amount, not a running total; revision 0 plus the predecessor history fit this reading. Each added amount is a different number, so these are not duplicate rows.
- **Several vendors share the spec.** Searching specification 396370* returns only PO 194860.

Unresolved: the reason for each modification and the missing revision 4. The contract PDFs linked in the city dataset (eSMART viewer) may hold them.

## Exact evidence

- **Pinned query (City of Chicago Contracts dataset, rsxa-ify5):**
  `https://data.cityofchicago.org/resource/rsxa-ify5.json?$select=purchase_order_contract_number,revision_number,specification_number,purchase_order_description,contract_type,procurement_type,start_date,end_date,approval_date,department,vendor_name,vendor_id,award_amount&$where=purchase_order_contract_number%20in(%27194860%27,%2728455%27)&$order=purchase_order_contract_number,approval_date&$limit=1000`
- **SHA-256 of the download (fetched 2026-12-11):** `220d9a9b489b402707ebb3d9e2573ffb4eeff5d82abad5974704dc81e4db5e62`
- **Replay:** `run.py` reads only that file and writes `result.json` (totals, growth multiple, predecessor yearly rate), `transactions.csv` (every dated revision with running totals) and `chart.svg`.
- **Recalculate by hand:** open the query URL, keep rows with `purchase_order_contract_number = 194860`, add up `award_amount`: 16,828,000 + 0 + 8,414,000 + 24,000,000 + 11,179,800 + 43,800,000 = 104,221,800.

No individual is named; only the company, the city department and public record IDs.
