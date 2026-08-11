-- ============================================================
-- analysis_queries.sql
-- Telecom Network Performance Analytics
-- Schema + analysis queries used to power the BI dashboard
-- ============================================================

-- 1. Table schema
CREATE TABLE IF NOT EXISTS network_performance (
    date              DATE,
    site_id           VARCHAR(20),
    region            VARCHAR(50),
    technology        VARCHAR(5),
    latency_ms        DECIMAL(10,2),
    throughput_mbps   DECIMAL(10,2),
    packet_loss_pct   DECIMAL(5,2),
    call_drop_rate_pct DECIMAL(5,2),
    active_users      INT,
    degraded_flag     INT
);

-- 2. Daily network health summary by region
SELECT
    region,
    date,
    ROUND(AVG(latency_ms), 2)          AS avg_latency_ms,
    ROUND(AVG(throughput_mbps), 2)     AS avg_throughput_mbps,
    ROUND(AVG(packet_loss_pct), 2)     AS avg_packet_loss_pct,
    ROUND(AVG(call_drop_rate_pct), 2)  AS avg_call_drop_rate_pct,
    SUM(active_users)                  AS total_active_users
FROM network_performance
GROUP BY region, date
ORDER BY region, date;

-- 3. Sites with the most degraded-performance days (top offenders)
SELECT
    site_id,
    region,
    technology,
    SUM(degraded_flag)                 AS degraded_days,
    ROUND(AVG(call_drop_rate_pct), 2)  AS avg_call_drop_rate_pct
FROM network_performance
GROUP BY site_id, region, technology
HAVING SUM(degraded_flag) > 0
ORDER BY degraded_days DESC
LIMIT 10;

-- 4. Technology-level KPI comparison (2G vs 3G vs 4G vs 5G)
SELECT
    technology,
    ROUND(AVG(latency_ms), 2)         AS avg_latency_ms,
    ROUND(AVG(throughput_mbps), 2)    AS avg_throughput_mbps,
    ROUND(AVG(packet_loss_pct), 2)    AS avg_packet_loss_pct,
    ROUND(AVG(call_drop_rate_pct), 2) AS avg_call_drop_rate_pct
FROM network_performance
GROUP BY technology
ORDER BY avg_throughput_mbps DESC;

-- 5. Monthly trend of degraded-day rate (early warning indicator)
SELECT
    DATE_TRUNC('month', date)                              AS month,
    ROUND(100.0 * SUM(degraded_flag) / COUNT(*), 2)         AS degraded_rate_pct
FROM network_performance
GROUP BY DATE_TRUNC('month', date)
ORDER BY month;

-- 6. Regions ranked by average call drop rate (worst first)
SELECT
    region,
    ROUND(AVG(call_drop_rate_pct), 2) AS avg_call_drop_rate_pct,
    COUNT(DISTINCT site_id)           AS site_count
FROM network_performance
GROUP BY region
ORDER BY avg_call_drop_rate_pct DESC;
