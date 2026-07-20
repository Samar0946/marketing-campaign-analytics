import pandas as pd
import numpy as np

np.random.seed(42)

channels = ["Google Ads", "Meta Ads", "TikTok Ads", "Email", "Influencer"]
campaigns = {
    "Google Ads": ["Search - Brand", "Search - Generic", "Display Retargeting"],
    "Meta Ads": ["Prospecting - Lookalike", "Retargeting - Cart", "Awareness - Video"],
    "TikTok Ads": ["Spark Ads - GenZ", "In-Feed - Launch"],
    "Email": ["Newsletter - Weekly", "Abandoned Cart Flow"],
    "Influencer": ["Micro-Influencer Wave 1", "Micro-Influencer Wave 2"],
}

channel_ctr_base = {"Google Ads": 0.045, "Meta Ads": 0.018, "TikTok Ads": 0.012, "Email": 0.03, "Influencer": 0.02}
channel_cpc_base = {"Google Ads": 1.4, "Meta Ads": 0.65, "TikTok Ads": 0.4, "Email": 0.1, "Influencer": 0.55}
channel_cvr_base = {"Google Ads": 0.07, "Meta Ads": 0.045, "TikTok Ads": 0.03, "Email": 0.09, "Influencer": 0.035}
channel_aov_base = {"Google Ads": 65, "Meta Ads": 55, "TikTok Ads": 40, "Email": 60, "Influencer": 48}

dates = pd.date_range("2026-01-01", "2026-06-30", freq="D")

rows = []
for date in dates:
    week_factor = 1 + 0.15 * np.sin(2 * np.pi * date.dayofyear / 30)  # mild seasonality
    weekend_factor = 0.85 if date.weekday() >= 5 else 1.0
    for channel in channels:
        for campaign in campaigns[channel]:
            impressions = int(np.random.normal(8000, 2000) * week_factor * weekend_factor)
            impressions = max(impressions, 200)

            ctr = max(np.random.normal(channel_ctr_base[channel], 0.004), 0.002)
            clicks = int(impressions * ctr)

            cpc = max(np.random.normal(channel_cpc_base[channel], channel_cpc_base[channel] * 0.15), 0.05)
            cost = round(clicks * cpc, 2)

            cvr = max(np.random.normal(channel_cvr_base[channel], 0.01), 0.005)
            conversions = int(clicks * cvr)

            aov = max(np.random.normal(channel_aov_base[channel], 8), 15)
            revenue = round(conversions * aov, 2)

            rows.append({
                "date": date.strftime("%Y-%m-%d"),
                "channel": channel,
                "campaign": campaign,
                "impressions": impressions,
                "clicks": clicks,
                "cost_eur": cost,
                "conversions": conversions,
                "revenue_eur": revenue,
            })

df = pd.DataFrame(rows)
df.to_csv("data/marketing_campaign_data.csv", index=False)
print(df.shape)
print(df.head())
