import collections
import csv
import json
from pathlib import Path

PO = "15304"
MIDWAY_OLD, MIDWAY_NEW = "24782", "194124"

manifest = json.loads(Path("/inputs/manifest.json").read_text())


def load(fragment):
    entry = next(m for m in manifest if fragment in m["canonicalId"])
    return json.loads(Path(entry["path"]).read_text()), entry


contracts, contracts_src = load("rsxa-ify5.json?purchase_order_contract_number=15304")
payments, payments_src = load("s4vu-giwb.json?contract_number=15304")
shuttle, shuttle_src = load("upper(purchase_order_description)")

revisions = sorted(contracts, key=lambda r: int(r["revision_number"]))
assert all(r["purchase_order_contract_number"] == PO for r in revisions)
original = revisions[0]
assert original["revision_number"] == "0"
original_amount = float(original["award_amount"])
original_end = original["end_date"][:10]
total_authorized = sum(float(r.get("award_amount", 0)) for r in revisions)
final_end = max(r["end_date"][:10] for r in revisions)

extensions = []
previous_end = original_end
for r in revisions:
    end = r["end_date"][:10]
    if end > previous_end:
        extensions.append({"revision": int(r["revision_number"]), "approved": r["approval_date"][:10],
                           "newEndDate": end, "amountAddedUsd": float(r.get("award_amount", 0))})
        previous_end = end
added_after_original_term = sum(float(r.get("award_amount", 0)) for r in revisions
                                if r["end_date"][:10] > original_end)

paid_by_year = collections.Counter()
for p in payments:
    assert p["contract_number"] == PO
    paid_by_year[p["check_date"][-4:]] += float(p["amount"])
paid_total = sum(paid_by_year.values())
paid_original_term_years = sum(v for y, v in paid_by_year.items() if y <= "2017")
paid_since_2019 = sum(v for y, v in paid_by_year.items() if y >= "2019")
vendors = sorted({p["vendor_name"] for p in payments})

shuttle_pos = collections.defaultdict(list)
for r in shuttle:
    shuttle_pos[r["purchase_order_contract_number"]].append(r)
shuttle_summary = []
for po, rs in sorted(shuttle_pos.items()):
    shuttle_summary.append({
        "po": po, "vendor": rs[0]["vendor_name"], "spec": rs[0].get("specification_number"),
        "description": rs[0].get("purchase_order_description", "")[:90],
        "firstApproval": min(r.get("approval_date", "")[:10] for r in rs),
        "lastEndDate": max(r.get("end_date", "")[:10] for r in rs),
        "totalAwardUsd": round(sum(float(r.get("award_amount", 0)) for r in rs), 2),
        "revisions": len(rs)})
ohare_service_after_2008 = [s for s in shuttle_summary
                            if "O'HARE" in s["description"].upper() and s["firstApproval"] >= "2008-01-01"
                            and s["po"] != PO and "SERVICE" in s["description"].upper()]
midway = {s["po"]: s for s in shuttle_summary if s["po"] in (MIDWAY_OLD, MIDWAY_NEW)}

with open("/out/revisions.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["revision", "approval_date", "end_date", "award_amount_usd", "procurement_type", "vendor_name"])
    for r in revisions:
        w.writerow([r["revision_number"], r["approval_date"][:10], r["end_date"][:10],
                    r.get("award_amount", "0"), r.get("procurement_type", ""), r["vendor_name"]])

with open("/out/payments_by_year.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "paid_usd"])
    for y in sorted(paid_by_year):
        w.writerow([y, f"{paid_by_year[y]:.2f}"])

years = sorted(paid_by_year)
width, height, left, bottom = 760, 320, 60, 40
peak = max(paid_by_year.values())
bar_w = (width - left - 20) / len(years)
bars = []
for i, y in enumerate(years):
    h = (height - bottom - 30) * paid_by_year[y] / peak
    x = left + i * bar_w
    color = "#9aa5b1" if y <= "2017" else "#c2410c"
    bars.append(f'<rect x="{x + 2:.1f}" y="{height - bottom - h:.1f}" width="{bar_w - 4:.1f}" height="{h:.1f}" fill="{color}"/>'
                f'<text x="{x + bar_w / 2:.1f}" y="{height - bottom + 14}" font-size="10" text-anchor="middle">{y[2:]}</text>')
Path("/out/chart.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" font-family="sans-serif">'
    f'<rect width="100%" height="100%" fill="#fff"/>'
    f'<text x="{left}" y="18" font-size="13">PO 15304 O\'Hare shuttle buses: paid per year (grey = original 10-year term, orange = extensions)</text>'
    f'<text x="{left - 8}" y="{height - bottom - (height - bottom - 30)}" font-size="10" text-anchor="end">${peak / 1e6:.0f}M</text>'
    f'<text x="{left - 8}" y="{height - bottom}" font-size="10" text-anchor="end">$0</text>'
    + "".join(bars) + "</svg>")

result = {
    "claim": "PO 15304 (shuttle buses at O'Hare) was bid in 2007 for a 10-year term ending 2018-04-18 at "
             "$46.2M; extensions kept it running to 2026-10-16 and the city paid $207.2M.",
    "po": PO,
    "department": original["department"],
    "vendor": original["vendor_name"],
    "specificationNumber": original.get("specification_number"),
    "procurementType": original.get("procurement_type"),
    "originalApprovalDate": original["approval_date"][:10],
    "originalStartDate": original["start_date"][:10],
    "originalEndDate": original_end,
    "originalAwardUsd": original_amount,
    "finalEndDate": final_end,
    "totalAuthorizedUsd": round(total_authorized, 2),
    "growthMultiple": round(total_authorized / original_amount, 2),
    "addedByRevisionsThatExtendedTermUsd": round(added_after_original_term, 2),
    "termExtensions": extensions,
    "revisionCount": len(revisions),
    "paymentsVendorNames": vendors,
    "paymentsRows": len(payments),
    "paidTotalUsd": round(paid_total, 2),
    "paid2008to2017Usd": round(paid_original_term_years, 2),
    "paid2019to2026Usd": round(paid_since_2019, 2),
    "paidByYearUsd": {y: round(paid_by_year[y], 2) for y in years},
    "otherOhareShuttleServiceContractsAwardedSince2008": ohare_service_after_2008,
    "midwayComparison": midway,
    "allAviationShuttleContracts": shuttle_summary,
    "sources": [contracts_src["canonicalId"], payments_src["canonicalId"], shuttle_src["canonicalId"]],
    "claimedState": "supported",
}
Path("/out/result.json").write_text(json.dumps(result, indent=1))
print(json.dumps({k: result[k] for k in ("originalAwardUsd", "originalEndDate", "finalEndDate",
                                          "totalAuthorizedUsd", "paidTotalUsd", "growthMultiple")}))
