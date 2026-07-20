import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

plt.rcParams["figure.dpi"] = 130
COLORS = ["#1F4E79", "#2E86AB", "#5DA9E9", "#8FC1E3", "#F2A65A"]

df = pd.read_csv("data/marketing_campaign_data.csv", parse_dates=["date"])

# --- KPI calculations ---
df["ctr"] = df["clicks"] / df["impressions"]
df["cpc"] = df["cost_eur"] / df["clicks"]
df["cvr"] = df["conversions"] / df["clicks"]
df["roas"] = df["revenue_eur"] / df["cost_eur"]

summary = df.groupby("channel").agg(
    impressions=("impressions", "sum"),
    clicks=("clicks", "sum"),
    cost_eur=("cost_eur", "sum"),
    conversions=("conversions", "sum"),
    revenue_eur=("revenue_eur", "sum"),
).reset_index()
summary["ctr"] = summary["clicks"] / summary["impressions"]
summary["cpc"] = summary["cost_eur"] / summary["clicks"]
summary["cvr"] = summary["conversions"] / summary["clicks"]
summary["roas"] = summary["revenue_eur"] / summary["cost_eur"]
summary = summary.sort_values("roas", ascending=False)
summary.to_csv("data/channel_summary.csv", index=False)
print(summary.round(3))

overall_cost = df["cost_eur"].sum()
overall_revenue = df["revenue_eur"].sum()
overall_roas = overall_revenue / overall_cost
overall_ctr = df["clicks"].sum() / df["impressions"].sum()
overall_cvr = df["conversions"].sum() / df["clicks"].sum()
print(f"\nOverall ROAS: {overall_roas:.2f}x | CTR: {overall_ctr:.2%} | CVR: {overall_cvr:.2%}")

# --- Chart 1: ROAS by channel ---
fig, ax = plt.subplots(figsize=(7, 4.2))
bars = ax.barh(summary["channel"], summary["roas"], color=COLORS)
ax.set_xlabel("ROAS (Revenue / Cost)")
ax.set_title("Return on Ad Spend by Channel (Jan\u2013Jun 2026)", fontsize=12, fontweight="bold")
ax.axvline(1, color="gray", linestyle="--", linewidth=1)
for bar, val in zip(bars, summary["roas"]):
    ax.text(val + 0.05, bar.get_y() + bar.get_height() / 2, f"{val:.2f}x", va="center", fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("charts/01_roas_by_channel.png")
plt.close()

# --- Chart 2: Monthly spend vs revenue ---
monthly = df.set_index("date").resample("ME").agg(cost_eur=("cost_eur", "sum"), revenue_eur=("revenue_eur", "sum"))
monthly.index = monthly.index.strftime("%b %Y")
fig, ax = plt.subplots(figsize=(7.5, 4.2))
x = range(len(monthly))
width = 0.35
ax.bar([i - width/2 for i in x], monthly["cost_eur"], width, label="Ad Spend", color="#8FC1E3")
ax.bar([i + width/2 for i in x], monthly["revenue_eur"], width, label="Revenue", color="#1F4E79")
ax.set_xticks(list(x))
ax.set_xticklabels(monthly.index)
ax.set_ylabel("EUR")
ax.set_title("Monthly Ad Spend vs. Revenue", fontsize=12, fontweight="bold")
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("charts/02_monthly_spend_vs_revenue.png")
plt.close()

# --- Chart 3: CTR vs CVR by channel (scatter, bubble = spend) ---
fig, ax = plt.subplots(figsize=(7, 4.5))
sizes = (summary["cost_eur"] / summary["cost_eur"].max()) * 1500 + 100
scatter = ax.scatter(summary["ctr"] * 100, summary["cvr"] * 100, s=sizes, c=COLORS[:len(summary)], alpha=0.75, edgecolors="white", linewidth=1.5)
for _, row in summary.iterrows():
    ax.annotate(row["channel"], (row["ctr"] * 100, row["cvr"] * 100), textcoords="offset points", xytext=(8, 4), fontsize=9)
ax.set_xlabel("CTR (%)")
ax.set_ylabel("Conversion Rate (%)")
ax.set_title("Click-Through vs. Conversion Rate by Channel\n(bubble size = total spend)", fontsize=12, fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("charts/03_ctr_vs_cvr_bubble.png")
plt.close()

# --- Chart 4: Weekly ROAS trend ---
weekly = df.set_index("date").resample("W").agg(cost_eur=("cost_eur", "sum"), revenue_eur=("revenue_eur", "sum"))
weekly["roas"] = weekly["revenue_eur"] / weekly["cost_eur"]
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(weekly.index, weekly["roas"], color="#1F4E79", linewidth=2)
ax.axhline(overall_roas, color="#F2A65A", linestyle="--", linewidth=1, label=f"Avg ROAS ({overall_roas:.2f}x)")
ax.set_ylabel("ROAS")
ax.set_title("Weekly ROAS Trend (Jan\u2013Jun 2026)", fontsize=12, fontweight="bold")
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("charts/04_weekly_roas_trend.png")
plt.close()

print("\nCharts saved to /charts")
