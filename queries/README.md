# Toast Tables International Analysis - SQL Queries

This folder contains all SQL queries used in the international Tables analysis.

## Files

- **`tables_international_queries.sql`** - Complete set of SQL queries organized by analysis type

## Query Categories

### 1. Overall Performance (All Teams)
- `international_tables_pm_methodology_overall` - Overall win rates by country
- `international_tables_pm_methodology_all_segments` - Segment breakdown (Switcher, NRO, Upsell)

### 2. Growth Sales Team Analysis
- `international_tables_growth_sales_overall` - Growth Sales team performance
- `international_tables_growth_sales_all_segments` - Growth Sales by segment

### 3. Churn & Downsell Analysis
- `tables_downsell_by_country` - Churn rates by country

### 4. Supporting Queries
- `international_tables_teams` - Call volume breakdown by sales team

## How to Use

1. Open Snowflake SQL worksheet
2. Copy desired query from `tables_international_queries.sql`
3. Run in your Snowflake environment

## Data Sources

- `TOAST.GTM.OPPORTUNITY` - Salesforce opportunity data
- `TOAST.GTM.CHORUS_CALLS` - Recorded sales calls
- `TOAST.ANALYTICS_CORE.ACCOUNT` - Customer/account data
- `TOAST.GTM.UPSELL_DOWNSELL_OPPORTUNITY` - Churn data

## Key Filters

All queries use consistent filters:
- **Time Period:** Last 365 days
- **Markets:** Canada, UK, Ireland
- **Product ID:** `OPPORTUNITY_SPECIAL_TERMS_PICKLIST ILIKE '%Toast Tables%'`
- **Chorus Keyword:** `KEYWORDS_IN_CALL ILIKE '%Toast Tables%'`

## Notes

- All queries use `COUNT(DISTINCT OPPORTUNITY_ID)` to prevent double-counting
- Matching logic: Direct Opp ID match with account-level fallback
- 100% direct match rate achieved internationally (no fallback needed)
- Queries match US analysis methodology for apples-to-apples comparison

---

For questions or modifications, contact Toast Tables Product Team.

