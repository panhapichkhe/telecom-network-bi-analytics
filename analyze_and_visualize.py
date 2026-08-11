"""
analyze_and_visualize.py
Loads network_performance.csv, runs KPI analysis (mirroring the SQL queries
in analysis_queries.sql), and produces a summary dashboard image.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df = pd.read_csv("network_performance.csv", parse_dates=["date"])

# --- 1. Technology-level KPI comparison ---
tech_summary = df.groupby("technology").agg(
    avg_latency_ms=("latency_ms", "mean"),
    avg_throughput_mbps=("throughput_mbps", "mean"),
    avg_call_drop_rate_pct=("call_drop_rate_pct", "mean"),
).round(2).reindex(["2G", "3G", "4G", "5G"])

# --- 2. Region-level call drop ranking ---
region_summary = df.groupby("region").agg(
    avg_call_drop_rate_pct=("call_drop_rate_pct", "mean"),
    site_count=("site_id", "nunique"),
).round(2).sort_values("avg_call_drop_rate_pct", ascending=False)

# --- 3. Top 10 sites by degraded days ---
top_offenders = (
    df.groupby(["site_id", "region", "technology"])["degraded_flag"]
    .sum()
    .reset_index()
    .rename(columns={"degraded_flag": "degraded_days"})
    .sort_values("degraded_days", ascending=False)
    .head(10)
)

# --- 4. Monthly degraded-day rate trend ---
df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()
monthly_trend = (
    df.groupby("month")["degraded_flag"].mean().mul(100).round(2)
)

# Save summary tables
tech_summary.to_csv("output_tech_summary.csv")
region_summary.to_csv("output_region_summary.csv")
top_offenders.to_csv("output_top_offenders.csv", index=False)

print("=== Technology KPI Summary ===")
print(tech_summary, "\n")
print("=== Region Call Drop Ranking ===")
print(region_summary, "\n")
print("=== Top 10 Degraded Sites ===")
print(top_offenders, "\n")

# --- Build a 4-panel dashboard image ---
fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("Telecom Network Performance Dashboard", fontsize=16, fontweight="bold")

# Panel 1: Throughput by technology
axes[0, 0].bar(tech_summary.index, tech_summary["avg_throughput_mbps"], color="#2563eb")
axes[0, 0].set_title("Avg Throughput by Technology (Mbps)")
axes[0, 0].set_ylabel("Mbps")

# Panel 2: Call drop rate by region
axes[0, 1].barh(region_summary.index, region_summary["avg_call_drop_rate_pct"], color="#dc2626")
axes[0, 1].set_title("Avg Call Drop Rate by Region (%)")
axes[0, 1].invert_yaxis()
axes[0, 1].set_xlabel("%")

# Panel 3: Monthly degraded-day rate trend
axes[1, 0].plot(monthly_trend.index, monthly_trend.values, marker="o", color="#059669")
axes[1, 0].set_title("Monthly Degraded-Day Rate (%)")
axes[1, 0].xaxis.set_major_formatter(mdates.DateFormatter("%b"))
axes[1, 0].set_ylabel("%")

# Panel 4: Top 5 degraded sites
top5 = top_offenders.head(5)
axes[1, 1].bar(top5["site_id"], top5["degraded_days"], color="#d97706")
axes[1, 1].set_title("Top 5 Sites by Degraded Days")
axes[1, 1].set_ylabel("Degraded Days")
axes[1, 1].tick_params(axis="x", rotation=45)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("dashboard.png", dpi=150)
print("Saved dashboard.png")
