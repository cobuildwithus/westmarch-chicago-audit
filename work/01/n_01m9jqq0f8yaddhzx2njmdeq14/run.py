import json
from datetime import date
from pathlib import Path

PO = "194860"
PREDECESSOR_PO = "28455"
SOURCE_SHA = "220d9a9b489b402707ebb3d9e2573ffb4eeff5d82abad5974704dc81e4db5e62"


def find_input():
    manifest = json.loads(Path("/inputs/manifest.json").read_text())
    items = manifest if isinstance(manifest, list) else manifest.get("inputs", manifest.get("files", []))
    for item in items:
        if SOURCE_SHA in json.dumps(item):
            for key in ("path", "localPath", "file"):
                if key in item:
                    p = Path(item[key])
                    return p if p.is_absolute() else Path("/inputs") / p
    for p in Path("/inputs").rglob("*"):
        if p.is_file() and SOURCE_SHA in p.name:
            return p
    raise SystemExit("pinned contracts query not found in /inputs")


def day(s):
    return date.fromisoformat(s[:10])


rows = json.loads(find_input().read_text())
current = sorted((r for r in rows if r["purchase_order_contract_number"] == PO), key=lambda r: int(r["revision_number"]))
previous = sorted((r for r in rows if r["purchase_order_contract_number"] == PREDECESSOR_PO), key=lambda r: int(r["revision_number"]))

base = next(r for r in current if r["revision_number"] == "0")
base_amount = float(base["award_amount"])
total = sum(float(r["award_amount"]) for r in current)
added = total - base_amount
end_dates = sorted({r["end_date"][:10] for r in current})
revisions = [int(r["revision_number"]) for r in current]
missing_revisions = [n for n in range(max(revisions) + 1) if n not in revisions]

prev_total = sum(float(r["award_amount"]) for r in previous)
prev_start = day(previous[0]["start_date"])
prev_end = max(day(r["end_date"]) for r in previous)
prev_years = (prev_end - prev_start).days / 365.25
cur_start = day(base["start_date"])
last_approval = max(day(r["approval_date"]) for r in current)
cur_years_elapsed = (last_approval - cur_start).days / 365.25
cur_term_years = (day(base["end_date"]) - cur_start).days / 365.25

result = {
    "claimedState": "observed",
    "contract": {
        "po": PO,
        "specification": base["specification_number"],
        "vendor": base["vendor_name"],
        "department": base["department"],
        "procurement_type": base["procurement_type"],
        "description": base["purchase_order_description"],
        "start_date": base["start_date"][:10],
        "end_date_values_across_revisions": end_dates,
    },
    "bid_award_usd": round(base_amount, 2),
    "added_by_modifications_usd": round(added, 2),
    "authorized_total_usd": round(total, 2),
    "growth_multiple": round(total / base_amount, 2),
    "revisions_in_public_dataset": revisions,
    "revision_numbers_missing_from_dataset": missing_revisions,
    "predecessor": {
        "po": PREDECESSOR_PO,
        "vendor": previous[0]["vendor_name"],
        "authorized_total_usd": round(prev_total, 2),
        "period": [str(prev_start), str(prev_end)],
        "usd_per_year": round(prev_total / prev_years),
    },
    "current_usd_per_year_authorized_so_far": round(total / cur_years_elapsed),
    "bid_award_usd_per_year": round(base_amount / cur_term_years),
}
Path("/out/result.json").write_text(json.dumps(result, indent=2))

lines = ["po,revision,approval_date,end_date,award_amount_usd,running_total_usd"]
for po_rows in (previous, current):
    running = 0.0
    for r in po_rows:
        running += float(r["award_amount"])
        lines.append(f'{r["purchase_order_contract_number"]},{r["revision_number"]},{r["approval_date"][:10]},{r["end_date"][:10]},{float(r["award_amount"]):.2f},{running:.2f}')
Path("/out/transactions.csv").write_text("\n".join(lines) + "\n")

W, H, L, B, T = 640, 320, 70, 260, 40
steps = [(day(r["approval_date"]), float(r["award_amount"])) for r in current]
xmin, xmax = date(2022, 7, 1), date(2027, 8, 1)
ymax = 110e6
def x(d): return L + (d - xmin).days / (xmax - xmin).days * (W - L - 20)
def y(v): return B - v / ymax * (B - T)
pts, run_total = [], 0.0
for d, v in steps:
    if pts:
        pts.append((x(d), y(run_total)))
    run_total += v
    pts.append((x(d), y(run_total)))
pts.append((x(day(base["end_date"])), y(run_total)))
path = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui,sans-serif" font-size="12">
<rect width="{W}" height="{H}" fill="#fff"/>
<text x="{L}" y="22" font-size="14" font-weight="600" fill="#111">PO {PO}: money authorized vs. original bid</text>
<line x1="{L}" y1="{B}" x2="{W-20}" y2="{B}" stroke="#999"/>
<line x1="{L}" y1="{y(base_amount):.1f}" x2="{x(day(base['end_date'])):.1f}" y2="{y(base_amount):.1f}" stroke="#888" stroke-dasharray="4 3"/>
<text x="{x(day(base['end_date']))-4:.1f}" y="{y(base_amount)-6:.1f}" text-anchor="end" fill="#555">Bid award ${base_amount/1e6:.1f}M</text>
<polyline points="{path}" fill="none" stroke="#c0392b" stroke-width="2.5"/>
<text x="{x(day(base['end_date']))-4:.1f}" y="{y(total)-8:.1f}" text-anchor="end" fill="#c0392b" font-weight="600">Authorized ${total/1e6:.1f}M</text>
<line x1="{x(day(base['end_date'])):.1f}" y1="{T}" x2="{x(day(base['end_date'])):.1f}" y2="{B}" stroke="#555"/>
<text x="{x(day(base['end_date']))-4:.1f}" y="{B-6}" text-anchor="end" fill="#555">End date 2027-07-31 (never moved)</text>
'''
for v in (0, 25e6, 50e6, 75e6, 100e6):
    svg += f'<text x="{L-6}" y="{y(v)+4:.1f}" text-anchor="end" fill="#555">${v/1e6:.0f}M</text>\n'
for yr in range(2023, 2028):
    svg += f'<text x="{x(date(yr,1,1)):.1f}" y="{B+18}" text-anchor="middle" fill="#555">{yr}</text>\n'
svg += "</svg>\n"
Path("/out/chart.svg").write_text(svg)
print(json.dumps({k: result[k] for k in ("bid_award_usd", "authorized_total_usd", "growth_multiple")}))
