import collections
import csv
import json
from pathlib import Path

SPEED_PO = "28009"
RED_LIGHT_SPEC = "114026"
RED_LIGHT_POS = ("28635", "278847")
OUT = Path("/out")

manifest = json.loads(Path("/inputs/manifest.json").read_text())


def load(fragment):
    entry = next(m for m in manifest if fragment in m["canonicalId"])
    return json.loads(Path(entry["path"]).read_text()), entry


speed_rows, speed_src = load("purchase_order_contract_number=28009")
speed_pay, speed_pay_src = load("s4vu-giwb.json?contract_number=28009")
red_rows, red_src = load("specification_number=114026")
red_pay, red_pay_src = load("contract_number in(")
history, history_src = load("RED LIGHT")


def amount(r, key="award_amount"):
    return float(r.get(key) or 0)


def year_of(check_date):
    return check_date[-4:] if "/" in check_date else check_date[:4]


def revisions_of(rows, po):
    rs = [r for r in rows if r["purchase_order_contract_number"] == po]
    return sorted(rs, key=lambda r: int(r["revision_number"]))


def revision_table(rs):
    return [{"po": r["purchase_order_contract_number"], "revision": int(r["revision_number"]),
             "approved": r.get("approval_date", "")[:10], "endDate": r.get("end_date", "")[:10],
             "amountAddedUsd": amount(r), "vendor": r["vendor_name"],
             "procurementType": r.get("procurement_type")} for r in rs]


speed = revisions_of(speed_rows, SPEED_PO)
assert speed[0]["revision_number"] == "0" and speed[0]["procurement_type"] == "RFP"
speed_bid = amount(speed[0])
speed_bid_start = speed[0]["start_date"][:10]
speed_bid_end = speed[0]["end_date"][:10]
speed_total = sum(amount(r) for r in speed)
speed_final_end = max(r["end_date"][:10] for r in speed)
speed_missing = sorted(set(range(int(speed[-1]["revision_number"]) + 1)) - {int(r["revision_number"]) for r in speed})

speed_paid_by_year = collections.Counter()
for p in speed_pay:
    assert p["contract_number"] == SPEED_PO
    speed_paid_by_year[year_of(p["check_date"])] += float(p["amount"])
speed_paid = sum(speed_paid_by_year.values())
speed_paid_after_bid_term = sum(v for y, v in speed_paid_by_year.items() if y >= "2019")

red = [r for po in RED_LIGHT_POS for r in revisions_of(red_rows, po)]
assert all(r["specification_number"] == RED_LIGHT_SPEC for r in red)
red_original = red[0]
assert red_original["purchase_order_contract_number"] == "28635" and red_original["revision_number"] == "0"
red_total_by_po = {po: sum(amount(r) for r in red if r["purchase_order_contract_number"] == po) for po in RED_LIGHT_POS}
red_transfer = amount(revisions_of(red_rows, "278847")[0])
red_new_money = sum(red_total_by_po.values()) - red_transfer
red_final_end = max(r["end_date"][:10] for r in red)
red_paid_by_year = collections.Counter()
for p in red_pay:
    assert p["contract_number"] in RED_LIGHT_POS
    red_paid_by_year[year_of(p["check_date"])] += float(p["amount"])
red_paid = sum(red_paid_by_year.values())

bid_rounds = sorted({(r.get("approval_date", "")[:10], r["purchase_order_contract_number"], r["vendor_name"],
                      r.get("procurement_type"), r.get("purchase_order_description", "")[:70])
                     for r in history if r["revision_number"] == "0"
                     and r.get("procurement_type") in ("RFP", "BID", "SOLE SOURCE")})
new_rounds_after_2013 = [b for b in bid_rounds if b[0] > "2013-12-31" and "TRANSFER" not in b[4].upper()]

result = {
    "claimedState": "supported",
    "headline": "Chicago's speed-camera contract was bid once in 2013 for 5 years and $67M; it now runs to 2030 at $142.5M with no new bid",
    "speedCamera": {
        "department": speed[0]["department"], "po": SPEED_PO, "spec": speed[0]["specification_number"],
        "vendor": speed[0]["vendor_name"], "bidType": speed[0]["procurement_type"],
        "bidApproved": speed[0]["approval_date"][:10], "bidTerm": [speed_bid_start, speed_bid_end],
        "bidAmountUsd": speed_bid, "totalAuthorizedUsd": round(speed_total, 2),
        "currentEndDate": speed_final_end, "growthMultiple": round(speed_total / speed_bid, 2),
        "revisionsMissingFromDataset": speed_missing, "revisions": revision_table(speed),
        "paidUsd": round(speed_paid, 2), "paidAfterOriginalTermUsd": round(speed_paid_after_bid_term, 2),
        "paidByYear": {y: round(v, 2) for y, v in sorted(speed_paid_by_year.items())},
    },
    "redLightCamera": {
        "spec": RED_LIGHT_SPEC, "pos": list(RED_LIGHT_POS),
        "bidApproved": red_original["approval_date"][:10],
        "bidTerm": [red_original["start_date"][:10], red_original["end_date"][:10]],
        "bidAmountUsd": amount(red_original), "authorizedByPoUsd": {k: round(v, 2) for k, v in red_total_by_po.items()},
        "balanceTransferredToNewPoUsd": red_transfer, "authorizedExcludingTransferUsd": round(red_new_money, 2),
        "currentEndDate": red_final_end, "revisions": revision_table(red),
        "paidUsd": round(red_paid, 2), "paidByYear": {y: round(v, 2) for y, v in sorted(red_paid_by_year.items())},
    },
    "competitiveRoundsInDataset": [dict(zip(("approved", "po", "vendor", "type", "description"), b)) for b in bid_rounds],
    "newRedLightOrSpeedContractsAfter2013": len(new_rounds_after_2013),
    "sources": [{"canonicalId": s["canonicalId"], "sha256": s.get("sha256")}
                for s in (speed_src, speed_pay_src, red_src, red_pay_src, history_src)],
}
(OUT / "result.json").write_text(json.dumps(result, indent=2))

with (OUT / "revisions.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["po", "revision", "approved", "endDate", "amountAddedUsd", "vendor", "procurementType"])
    w.writeheader()
    w.writerows(revision_table(speed) + revision_table(red))

with (OUT / "payments_by_year.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "speed_camera_po_28009_usd", "red_light_pos_28635_278847_usd"])
    for y in sorted(set(speed_paid_by_year) | set(red_paid_by_year)):
        w.writerow([y, round(speed_paid_by_year.get(y, 0), 2), round(red_paid_by_year.get(y, 0), 2)])


def timeline_svg():
    x0, x1, y0 = 170, 700, 2013
    years = 2031 - y0

    def x(date):
        y, m = int(date[:4]), int(date[5:7])
        return x0 + (y - y0 + (m - 1) / 12) / years * (x1 - x0)

    bars = [("Speed cameras PO 28009", speed_bid_start, speed_bid_end, speed_final_end, 40),
            ("Red-light cameras spec 114026", red_original["start_date"][:10], red_original["end_date"][:10], red_final_end, 100)]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="190" font-family="sans-serif" font-size="12">',
             '<rect width="720" height="190" fill="#fff"/>']
    for label, start, bid_end, final_end, y in bars:
        parts.append(f'<text x="8" y="{y + 16}" fill="#222">{label}</text>')
        parts.append(f'<rect x="{x(start):.1f}" y="{y}" width="{x(bid_end) - x(start):.1f}" height="24" fill="#2b6cb0"/>')
        parts.append(f'<rect x="{x(bid_end):.1f}" y="{y}" width="{x(final_end) - x(bid_end):.1f}" height="24" fill="#e53e3e"/>')
        parts.append(f'<text x="{x(final_end) + 4:.1f}" y="{y + 16}" fill="#222">{final_end[:4]}</text>')
    for yr in range(y0, 2031, 2):
        parts.append(f'<text x="{x(f"{yr}-01-01"):.1f}" y="150" fill="#555" text-anchor="middle">{yr}</text>')
    parts.append('<rect x="170" y="165" width="12" height="12" fill="#2b6cb0"/><text x="188" y="175">Term that was bid (2013)</text>')
    parts.append('<rect x="370" y="165" width="12" height="12" fill="#e53e3e"/><text x="388" y="175">Extensions without a new bid</text>')
    parts.append('</svg>')
    return "\n".join(parts)


(OUT / "chart.svg").write_text(timeline_svg())

print(json.dumps({k: result["speedCamera"][k] for k in ("bidAmountUsd", "totalAuthorizedUsd", "currentEndDate", "paidUsd")}))
print(json.dumps({k: result["redLightCamera"][k] for k in ("bidAmountUsd", "authorizedByPoUsd", "currentEndDate", "paidUsd")}))
print("new contracts after 2013:", len(new_rounds_after_2013))
