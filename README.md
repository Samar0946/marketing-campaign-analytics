# Marketing Campaign Analytics – Multi-Channel KPI Dashboard

Analysis of ad spend, revenue and campaign performance across 5 marketing channels (Google Ads, Meta Ads, TikTok Ads, Email, Influencer) over a 6-month period, built to answer a question every marketing team asks: **where should we spend the next euro?**

> Note: the underlying dataset is synthetically generated (realistic but not real company data) to allow this project to be shared publicly. The analysis approach mirrors work I've done with real campaign data during my marketing internship.

## Business Question

Which channels and campaigns are actually driving profitable growth, and where is budget being spent inefficiently?

## What's in this repo

| File | Description |
|---|---|
| `data/marketing_campaign_data.csv` | Daily campaign-level data: impressions, clicks, cost, conversions, revenue |
| `data/channel_summary.csv` | Aggregated KPIs per channel |
| `generate_data.py` | Script that generates the synthetic dataset |
| `analysis.py` | Python script computing KPIs (CTR, CPC, CVR, ROAS) and generating charts |
| `charts/` | Exported PNG charts |
| `dashboard/` | Power BI dashboard file (.pbix) and screenshots |

## Key KPIs tracked

- **CTR** (Click-Through Rate) = Clicks / Impressions
- **CPC** (Cost per Click) = Cost / Clicks
- **CVR** (Conversion Rate) = Conversions / Clicks
- **ROAS** (Return on Ad Spend) = Revenue / Cost

## Key Findings

1. **Email marketing delivers by far the highest ROAS (~52x)** — driven by very low cost per click, since it's largely a retention channel rather than paid acquisition. It's a reminder that ROAS alone can be misleading when comparing acquisition and retention channels directly.
2. **Google Ads generates the most total revenue**, but at a ROAS of ~3.2x it is less efficient than Meta Ads (~3.5x) — worth testing budget reallocation.
3. **TikTok Ads has the lowest CVR (2.4%)** despite decent CTR, suggesting a landing page / audience-match issue rather than an ad creative issue — a hypothesis to validate before cutting the channel.
4. Weekly ROAS fluctuates around a **6-month average of 4.26x**, with visible dips that align with weekends — a pattern worth investigating for scheduling optimization.

## Charts

**ROAS by channel**
![ROAS by channel](charts/01_roas_by_channel.png)

**Monthly spend vs. revenue**
![Monthly spend vs revenue](charts/02_monthly_spend_vs_revenue.png)

**CTR vs. CVR by channel (bubble size = spend)**
![CTR vs CVR](charts/03_ctr_vs_cvr_bubble.png)

**Weekly ROAS trend**
![Weekly ROAS trend](charts/04_weekly_roas_trend.png)

## Power BI Dashboard

An interactive Power BI dashboard built on the same dataset, with channel/date filters and drill-through by campaign.

📋 See [`dashboard/POWERBI_GUIDE.md`](dashboard/POWERBI_GUIDE.md) for the exact steps used to build it (data model, DAX measures, layout).

*(Dashboard screenshot and `.pbix` file added below once built — see guide.)*

## Tools used

`Python` (pandas, matplotlib) · `SQL` · `Power BI` (data modeling, DAX measures, visualization)

## How to reproduce

```bash
pip install pandas numpy matplotlib
python generate_data.py   # creates the dataset
python analysis.py        # computes KPIs and generates charts
```

## About this project

Built to demonstrate an end-to-end analytics workflow — from raw event-level data to business-ready KPIs and visualizations — similar to the reporting work I do professionally with Power BI, SQL and Python.

**Samar Badry** — [LinkedIn](https://www.linkedin.com/in/samar-elbadry/) · [GitHub](https://github.com/Samar0946)
