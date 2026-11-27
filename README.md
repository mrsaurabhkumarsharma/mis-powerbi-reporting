# MIS Reporting Layer and Power BI Dashboards

At **Abhaya International**, Sales, Purchase and Operations data sat in separate CRM, PMS and FMS systems, and reports were compiled by hand. I integrated the three systems into **one MIS reporting layer** and built **real-time Power BI dashboards** that department heads use for daily decisions.

> The dashboards and data belong to the company and are not public. This repository documents the approach. A walkthrough with sample data is available on request.

## Results

| Measure | Change |
|---|---|
| Manual reporting effort | about 45% less |
| Recurring report turnaround (Python and Apps Script automation) | about 40% faster |
| New-hire onboarding time (standardised MIS SOPs) | about 30% less |

## What I built

- **Data integration:** CRM, PMS and FMS data combined into one reporting layer
- **Data model:** clean fact and dimension tables in Power BI, with DAX measures for the KPIs each department agreed on
- **Dashboards:** daily sales, purchase and operations views for department heads
- **Automation:** Python and Google Apps Script jobs that pull, clean and publish recurring reports
- **SOPs:** standard MIS and cross-department reporting procedures

## How it works

```
CRM (sales)   --+
PMS (purchase) -+-->  Python / Apps Script  -->  MIS reporting layer  -->  Power BI dashboards
FMS (workflow) -+       (extract, clean)          (one data model)          (department heads)
```

## Tech stack

Power BI (DAX, Power Query, data modeling), Advanced Excel, SQL, Python (Pandas), Google Apps Script, Zoho CRM, Google Sheets

## My role

I led a 10-15 member MIS team, worked with Sales, R&D, Purchase, Operations and Marketing heads to define KPIs, and built the integration, data model and dashboards.

## Author

**Saurabh Kumar Sharma**, Automation Specialist  
[Portfolio](https://mrsaurabhkumarsharma.github.io) · [LinkedIn](https://www.linkedin.com/in/saurabh-sharma-7aa432416) · mrsaurabhkumarsharma@gmail.com
