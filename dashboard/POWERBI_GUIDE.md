# Building the Power BI Dashboard (step-by-step)

This part needs to be done on your own machine with Power BI Desktop (free download: https://powerbi.microsoft.com/desktop/), since it can't be generated automatically. It should take about 45–60 minutes. Steps:

## 1. Load the data
- Open Power BI Desktop → **Get Data** → **Text/CSV** → select `data/marketing_campaign_data.csv`
- Click **Transform Data** to open Power Query, and:
  - Confirm `date` is typed as **Date**
  - Confirm `cost_eur`, `revenue_eur` are typed as **Decimal Number**
  - Confirm `impressions`, `clicks`, `conversions` are typed as **Whole Number**
- Click **Close & Apply**

## 2. Create DAX measures
In the **Modeling** tab → **New Measure**, add these (this is the "DAX" skill mentioned in most Power BI job ads):

```DAX
Total Cost = SUM(marketing_campaign_data[cost_eur])
Total Revenue = SUM(marketing_campaign_data[revenue_eur])
Total Clicks = SUM(marketing_campaign_data[clicks])
Total Impressions = SUM(marketing_campaign_data[impressions])
Total Conversions = SUM(marketing_campaign_data[conversions])

CTR = DIVIDE([Total Clicks], [Total Impressions])
CVR = DIVIDE([Total Conversions], [Total Clicks])
CPC = DIVIDE([Total Cost], [Total Clicks])
ROAS = DIVIDE([Total Revenue], [Total Cost])
```

## 3. Build a date table (optional but recommended — shows you know the concept)
**Modeling** → **New Table**:
```DAX
DateTable = CALENDAR(MIN(marketing_campaign_data[date]), MAX(marketing_campaign_data[date]))
```
Mark it as a Date Table (Modeling → Mark as Date Table), then relate it to `marketing_campaign_data[date]`.

## 4. Build the report page
Suggested layout (one page is enough):

- **Top row — KPI cards**: Total Cost, Total Revenue, ROAS, CTR, CVR (use the *Card* visual)
- **Middle left — Bar chart**: `channel` (axis) vs `ROAS` (value) — matches `01_roas_by_channel.png`
- **Middle right — Line/column chart**: `date` (axis, by month) vs `Total Cost` and `Total Revenue`
- **Bottom — Table or matrix**: `channel` and `campaign` breakdown with CTR, CPC, CVR, ROAS columns
- **Slicers**: add slicers for `channel` and `date` so the dashboard is interactive

Use a consistent color (e.g. dark blue `#1F4E79`) to match the charts already in this repo.

## 5. Export a screenshot
- Arrange the page, then use **File → Export → Export to PDF**, or just take a clean screenshot of the report canvas
- Save it as `dashboard/dashboard_screenshot.png`, replacing the placeholder

## 6. (Optional) Publish to Web for an interactive link
Only do this because the data is synthetic — never do this with real/confidential company data.
- **File → Publish → Publish to Power BI** (needs a free Power BI account)
- In the Power BI Service, open the report → **File → Publish to web**
- Copy the embed link and paste it into the README where it says `[View interactive dashboard]`

## 7. Save the .pbix file
Save the Power BI file as `dashboard/marketing_campaign_dashboard.pbix` and add it to this folder before pushing to GitHub.
