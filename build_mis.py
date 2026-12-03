"""Merge CRM, PMS and FMS extracts into one MIS table (demo, stdlib only).

The output `out/mis.csv` is what a Power BI report would load as a single
fact table, one row per department.
"""
import csv
from pathlib import Path

def read(path):
    with open(path, newline="") as f:
        return {r["department"]: r for r in csv.DictReader(f)}

def build(data_dir):
    crm, pms, fms = (read(Path(data_dir) / f"{n}.csv") for n in ("crm", "pms", "fms"))
    rows = []
    for dept in sorted(crm):
        leads, won = int(crm[dept]["leads"]), int(crm[dept]["won"])
        inv, col = int(fms[dept]["invoiced"]), int(fms[dept]["collected"])
        active, delayed = int(pms[dept]["projects_active"]), int(pms[dept]["projects_delayed"])
        rows.append({
            "department": dept,
            "conversion_pct": round(100 * won / leads, 1) if leads else 0.0,
            "delayed_pct": round(100 * delayed / active, 1) if active else 0.0,
            "collection_pct": round(100 * col / inv, 1) if inv else 0.0,
            "outstanding": inv - col,
        })
    return rows

def write(rows, out_path):
    Path(out_path).parent.mkdir(exist_ok=True)
    with open(out_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
    rows = build("data")
    write(rows, "out/mis.csv")
    for r in rows:
        print(r)
