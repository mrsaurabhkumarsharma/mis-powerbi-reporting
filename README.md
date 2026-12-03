# MIS Reporting with Power BI

One MIS layer that brings CRM, project (PMS) and finance (FMS) data together, so department heads see conversion, delays and collections in a single Power BI dashboard.

> **Demo project.** The CSVs in `data/` are made-up sample data. The repo contains the data-preparation step only; there is no `.pbix` file. It is a small demo of the approach, not production code.

## Layout
- `build_mis.py` merges the three extracts into `out/mis.csv`, one row per department.
- `sql/mis_view.sql` is the same logic as a SQL view, for when the sources live in a database.

## Metrics
| Metric | Meaning |
|---|---|
| conversion_pct | leads won / leads |
| delayed_pct | delayed projects / active projects |
| collection_pct | collected / invoiced |
| outstanding | invoiced minus collected |

## Run
```
python build_mis.py
python -m unittest discover -s tests
```
In Power BI: Get Data > Text/CSV > `out/mis.csv` (or connect to the SQL view), then build cards and bar charts per department.
