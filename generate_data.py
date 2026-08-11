"""
generate_data.py
Generates a synthetic dataset simulating daily network performance metrics
(2G/3G/4G/5G) across multiple cell sites, similar to real RF monitoring data.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

# --- Config ---
NUM_SITES = 25
NUM_DAYS = 90
TECHNOLOGIES = ["2G", "3G", "4G", "5G"]
REGIONS = ["Phnom Penh", "Siem Reap", "Battambang", "Sihanoukville", "Kampong Cham"]

start_date = datetime(2026, 5, 1)
site_ids = [f"SITE-{i:03d}" for i in range(1, NUM_SITES + 1)]
site_region = {s: np.random.choice(REGIONS) for s in site_ids}
site_tech = {s: np.random.choice(TECHNOLOGIES, p=[0.1, 0.15, 0.45, 0.30]) for s in site_ids}

rows = []
for day_offset in range(NUM_DAYS):
    date = start_date + timedelta(days=day_offset)
    for site in site_ids:
        tech = site_tech[site]

        # Baseline KPIs, tech-dependent
        base_latency = {"2G": 120, "3G": 60, "4G": 25, "5G": 8}[tech]
        base_throughput = {"2G": 0.05, "3G": 2, "4G": 45, "5G": 220}[tech]  # Mbps

        # Random daily variation + occasional degradation events
        degraded = np.random.rand() < 0.06
        noise = np.random.normal(0, 0.08)

        latency_ms = round(base_latency * (1 + noise + (0.9 if degraded else 0)), 2)
        throughput_mbps = round(max(base_throughput * (1 - noise - (0.6 if degraded else 0)), 0.01), 2)
        packet_loss_pct = round(abs(np.random.normal(0.3 if not degraded else 4.5, 0.5)), 2)
        call_drop_rate_pct = round(abs(np.random.normal(0.5 if not degraded else 6.0, 0.8)), 2)
        active_users = int(np.random.normal(1500 if tech in ["4G", "5G"] else 400, 300))
        active_users = max(active_users, 10)

        rows.append({
            "date": date.strftime("%Y-%m-%d"),
            "site_id": site,
            "region": site_region[site],
            "technology": tech,
            "latency_ms": latency_ms,
            "throughput_mbps": throughput_mbps,
            "packet_loss_pct": packet_loss_pct,
            "call_drop_rate_pct": call_drop_rate_pct,
            "active_users": active_users,
            "degraded_flag": int(degraded),
        })

df = pd.DataFrame(rows)
df.to_csv("network_performance.csv", index=False)
print(f"Generated {len(df)} rows -> network_performance.csv")
print(df.head())
