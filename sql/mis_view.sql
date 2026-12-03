-- Same logic as build_mis.py, as a SQL view over three source tables.
CREATE VIEW mis AS
SELECT c.department,
       ROUND(100.0 * c.won / NULLIF(c.leads, 0), 1)               AS conversion_pct,
       ROUND(100.0 * p.projects_delayed / NULLIF(p.projects_active, 0), 1) AS delayed_pct,
       ROUND(100.0 * f.collected / NULLIF(f.invoiced, 0), 1)      AS collection_pct,
       f.invoiced - f.collected                                   AS outstanding
FROM crm c
JOIN pms p ON p.department = c.department
JOIN fms f ON f.department = c.department;
