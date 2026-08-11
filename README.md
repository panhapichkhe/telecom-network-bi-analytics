# Telecom Network Performance Analytics

A small BI/data analytics project analyzing network performance KPIs (latency, throughput, packet loss, call drop rate) across 25 simulated cell sites in Cambodia, spanning 2G/3G/4G/5G technologies.

Built to apply data analysis and BI skills (SQL + Python) to a domain I know well from hands-on RF network engineering work — turning raw performance metrics into decisions a network/operations team could act on.

## What it does

1. **`generate_data.py`** — generates a realistic synthetic dataset (`network_performance.csv`) with daily KPIs per site: latency, throughput, packet loss, call drop rate, active users, and a "degraded" flag for anomaly days.
2. **`analysis_queries.sql`** — SQL schema and queries for the core analysis: daily regional health summary, top degraded sites, technology-level KPI comparison, monthly degraded-day trend, and region ranking by call drop rate.
3. **`analyze_and_visualize.py`** — Python (pandas + matplotlib) version of the same analysis, producing summary CSVs and a 4-panel dashboard image (`dashboard.png`).

## Key findings (from the sample data)

- **5G delivers ~213 Mbps average throughput** vs. ~43 Mbps on 4G and under 2 Mbps on 3G/2G — expected, but useful as a baseline sanity check.
- **Kampong Cham region has the highest average call drop rate** (1.16%) among the five regions monitored.
- A small number of sites (e.g. `SITE-022`, `SITE-018`) account for a disproportionate share of degraded-performance days — worth prioritizing for field investigation.
- Degraded-day rate fluctuated month to month (5.4%–6.9% in this sample window), which is the kind of early-warning trend a monitoring dashboard should surface.

## Tech stack

- Python: pandas, matplotlib, numpy
- SQL: standard ANSI SQL (schema + analytical queries)
- Data visualization: 4-panel summary dashboard

## How to run

```bash
pip install pandas matplotlib numpy
python generate_data.py          # creates network_performance.csv
python analyze_and_visualize.py  # runs analysis, creates dashboard.png + summary CSVs
```

To run the SQL analysis, load `network_performance.csv` into any SQL database (Postgres, MySQL, SQLite) using the schema in `analysis_queries.sql`, then run the queries in that file.

## Why this project

I come from a telecom/RF network engineering background, where I spent nearly two years monitoring 2G–5G network performance and investigating issues. This project applies that same domain knowledge through a BI/data-analytics lens — SQL for structured querying, Python for analysis and visualization — to practice turning raw monitoring data into reporting a business or operations team could use.
