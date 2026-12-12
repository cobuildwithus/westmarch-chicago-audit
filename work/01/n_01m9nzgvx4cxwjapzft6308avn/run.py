import csv
import json
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

manifest = json.loads(Path("/inputs/manifest.json").read_text())
inputs = {}
for pin in manifest:
    query = parse_qs(urlsplit(pin["canonicalId"]).query)
    period = "2025" if "2025-01-01" in query["$where"][0] else "history"
    is_count = query["$select"][0] == "count(*) as total"
    inputs[period, is_count] = json.loads(Path(pin["path"]).read_text())

for period in ("2025", "history"):
    if len(inputs[period, False]) != int(inputs[period, True][0]["total"]):
        raise ValueError(f"{period} download row count does not match the pinned count")

def revision(row):
    value = row.get("revision_number", "")
    return int(value) if value.isascii() and value.isdecimal() else None

def contract(row):
    return row["department"], row.get("purchase_order_contract_number")

history = defaultdict(list)
for row in inputs["history", False]:
    if contract(row)[1] and row.get("approval_date") and revision(row) is not None:
        history[contract(row)].append(row)

groups = defaultdict(lambda: {"rows": 0, "negative_rows": 0, "missing_amount": 0})
reductions = []
exceptions = 0
unresolved = 0
for row in inputs["2025", False]:
    rev = revision(row)
    group = "unknown" if rev is None else "original" if rev == 0 else "revision"
    counts = groups[row["department"], group]
    counts["rows"] += 1
    if row.get("award_amount") is None:
        counts["missing_amount"] += 1
        unresolved += 1
        continue
    amount = Decimal(row["award_amount"])
    if amount >= 0:
        continue
    counts["negative_rows"] += 1
    exceptions += rev == 0
    unresolved += rev is None
    prior = [
        candidate for candidate in history[contract(row)]
        if rev is not None and revision(candidate) < rev
        and candidate["approval_date"] < row["approval_date"]
    ]
    original = [candidate for candidate in prior if revision(candidate) == 0]
    reductions.append({
        "department": row["department"],
        "contract_id": contract(row)[1],
        "approval_date": row["approval_date"][:10],
        "revision": rev,
        "change_usd": str(amount),
        "earlier_positive_rows": len(prior),
        "earlier_positive_originals": len(original),
    })

result = {
    "claimedState": "supported" if exceptions else "unobservable" if unresolved else "ruled_out",
    "hypothesis": "At least one recorded original award has a negative amount",
    "period": "2025 calendar-year approvals",
    "rows": len(inputs["2025", False]),
    "positive_history_rows": len(inputs["history", False]),
    "groups": [
        {"department": department, "record_type": group, **counts}
        for (department, group), counts in sorted(groups.items())
    ],
    "negative_rows": len(reductions),
    "negative_change_usd": str(sum(Decimal(row["change_usd"]) for row in reductions)),
    "with_earlier_positive_award": sum(row["earlier_positive_rows"] > 0 for row in reductions),
    "with_earlier_positive_original": sum(row["earlier_positive_originals"] > 0 for row in reductions),
}
out = Path("/out")
(out / "result.json").write_text(json.dumps(result, indent=2) + "\n")
with (out / "reductions.csv").open("w", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=[
        "department", "contract_id", "approval_date", "revision", "change_usd",
        "earlier_positive_rows", "earlier_positive_originals",
    ])
    writer.writeheader()
    writer.writerows(sorted(reductions, key=lambda row: (
        row["department"], row["approval_date"], row["contract_id"] or "",
    )))
