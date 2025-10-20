/*
 * Toast Tables International Analysis - SQL Queries
 * ==================================================
 * Date: October 20, 2025
 * Analyst: Mark Vaughan
 * 
 * This file contains all SQL queries used in the international Tables analysis.
 * Queries are organized by analysis type:
 * 1. Overall Performance (All Teams)
 * 2. Growth Sales Team Analysis
 * 3. Churn & Downsell Analysis
 * 4. Supporting Queries
 */

-- =============================================================================
-- 1. OVERALL PERFORMANCE (ALL TEAMS)
-- =============================================================================

-- Query: international_tables_pm_methodology_overall
-- Purpose: Overall win rates by country (all sales teams)
-- Returns: Country, opportunities, calls, won, lost, win rate, calls per opp

WITH params AS (SELECT 365::int AS days_back),

tables_opps AS (
  SELECT
    o.SALESFORCE_OPPORTUNITYID AS OPPORTUNITY_ID,
    o.SALESFORCE_ACCOUNTID AS ACCOUNT_ID,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.OPPORTUNITY_CLOSE_DATE,
    a.TOASTORDERS_COUNTRY
  FROM TOAST.GTM.OPPORTUNITY o
  INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON o.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
  WHERE o.OPPORTUNITY_SPECIAL_TERMS_PICKLIST ILIKE '%Toast Tables%'
    AND (o.OPPORTUNITY_CLOSE_DATE IS NULL
         OR o.OPPORTUNITY_CLOSE_DATE >= DATEADD(day, -(SELECT days_back FROM params), CURRENT_DATE()))
    AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE')
),

calls AS (
  SELECT
    c.CALL_ID,
    c.SALESFORCE_OPPORTUNITYID AS OPPORTUNITY_ID_FROM_CALL,
    c.SALESFORCE_ACCOUNTID AS ACCOUNT_ID,
    c.CALL_START_TIMESTAMP AS event_date
  FROM TOAST.GTM.CHORUS_CALLS c
  INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON c.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
  WHERE c.KEYWORDS_IN_CALL ILIKE '%Toast Tables%'
    AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE')
    AND c.CALL_START_TIMESTAMP >= DATEADD(day, -(SELECT days_back FROM params), CURRENT_DATE())
),

by_id AS (
  SELECT
    c.*,
    o.OPPORTUNITY_ID,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.TOASTORDERS_COUNTRY,
    'OPP_ID' AS MATCH_SOURCE
  FROM calls c
  JOIN tables_opps o
    ON c.OPPORTUNITY_ID_FROM_CALL = o.OPPORTUNITY_ID
),

by_acct AS (
  SELECT
    c.*,
    o.OPPORTUNITY_ID,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.TOASTORDERS_COUNTRY,
    'ACCOUNT_NEAREST' AS MATCH_SOURCE,
    ROW_NUMBER() OVER (
      PARTITION BY c.CALL_ID
      ORDER BY
        CASE WHEN o.OPPORTUNITY_CLOSE_DATE IS NULL THEN 1 ELSE 0 END,
        ABS(DATEDIFF('day', c.event_date, COALESCE(o.OPPORTUNITY_CLOSE_DATE, CURRENT_DATE())))
    ) AS rn
  FROM calls c
  JOIN tables_opps o
    ON o.ACCOUNT_ID = c.ACCOUNT_ID
  WHERE c.OPPORTUNITY_ID_FROM_CALL IS NULL
),

unified AS (
  SELECT * FROM by_id
  UNION ALL
  SELECT * EXCLUDE rn FROM by_acct WHERE rn = 1
)

SELECT
  TOASTORDERS_COUNTRY as country,
  COUNT(DISTINCT OPPORTUNITY_ID) as total_opportunities,
  COUNT(DISTINCT CALL_ID) as total_calls,
  COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISWON = TRUE THEN OPPORTUNITY_ID END) as won,
  COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISCLOSED = TRUE AND NOT OPPORTUNITY_ISWON THEN OPPORTUNITY_ID END) as lost,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISWON = TRUE THEN OPPORTUNITY_ID END) / 
        NULLIF(COUNT(DISTINCT OPPORTUNITY_ID), 0), 1) as win_rate_pct,
  ROUND(1.0 * COUNT(DISTINCT CALL_ID) / NULLIF(COUNT(DISTINCT OPPORTUNITY_ID), 0), 2) as calls_per_opp,
  SUM(CASE WHEN MATCH_SOURCE = 'OPP_ID' THEN 1 ELSE 0 END) as direct_match_count,
  SUM(CASE WHEN MATCH_SOURCE = 'ACCOUNT_NEAREST' THEN 1 ELSE 0 END) as account_match_count
FROM unified
WHERE OPPORTUNITY_ISCLOSED = TRUE
GROUP BY TOASTORDERS_COUNTRY
ORDER BY TOASTORDERS_COUNTRY;


-- =============================================================================
-- Query: international_tables_pm_methodology_all_segments
-- Purpose: Segment breakdown by country (Switcher, NRO, Upsell)
-- Returns: Country, segment, opportunities, won, lost, win rate

WITH params AS (SELECT 365::int AS days_back),

tables_opps AS (
  SELECT
    o.SALESFORCE_OPPORTUNITYID AS OPPORTUNITY_ID,
    o.SALESFORCE_ACCOUNTID AS ACCOUNT_ID,
    o.OPPORTUNITY_TYPE,
    o.CUSTOMER_SEGMENT,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.OPPORTUNITY_CLOSE_DATE,
    a.TOASTORDERS_COUNTRY
  FROM TOAST.GTM.OPPORTUNITY o
  INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON o.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
  WHERE o.OPPORTUNITY_SPECIAL_TERMS_PICKLIST ILIKE '%Toast Tables%'
    AND (o.OPPORTUNITY_CLOSE_DATE IS NULL
         OR o.OPPORTUNITY_CLOSE_DATE >= DATEADD(day, -(SELECT days_back FROM params), CURRENT_DATE()))
    AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE')
),

calls AS (
  SELECT
    c.CALL_ID,
    c.SALESFORCE_OPPORTUNITYID AS OPPORTUNITY_ID_FROM_CALL,
    c.SALESFORCE_ACCOUNTID AS ACCOUNT_ID,
    c.CALL_START_TIMESTAMP AS event_date
  FROM TOAST.GTM.CHORUS_CALLS c
  INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON c.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
  WHERE c.KEYWORDS_IN_CALL ILIKE '%Toast Tables%'
    AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE')
    AND c.CALL_START_TIMESTAMP >= DATEADD(day, -(SELECT days_back FROM params), CURRENT_DATE())
),

by_id AS (
  SELECT
    c.*,
    o.OPPORTUNITY_ID,
    o.CUSTOMER_SEGMENT,
    o.OPPORTUNITY_TYPE,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.TOASTORDERS_COUNTRY,
    'OPP_ID' AS MATCH_SOURCE
  FROM calls c
  JOIN tables_opps o
    ON c.OPPORTUNITY_ID_FROM_CALL = o.OPPORTUNITY_ID
),

by_acct AS (
  SELECT
    c.*,
    o.OPPORTUNITY_ID,
    o.CUSTOMER_SEGMENT,
    o.OPPORTUNITY_TYPE,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.TOASTORDERS_COUNTRY,
    'ACCOUNT_NEAREST' AS MATCH_SOURCE,
    ROW_NUMBER() OVER (
      PARTITION BY c.CALL_ID
      ORDER BY
        CASE WHEN o.OPPORTUNITY_CLOSE_DATE IS NULL THEN 1 ELSE 0 END,
        ABS(DATEDIFF('day', c.event_date, COALESCE(o.OPPORTUNITY_CLOSE_DATE, CURRENT_DATE())))
    ) AS rn
  FROM calls c
  JOIN tables_opps o
    ON o.ACCOUNT_ID = c.ACCOUNT_ID
  WHERE c.OPPORTUNITY_ID_FROM_CALL IS NULL
),

unified AS (
  SELECT * FROM by_id
  UNION ALL
  SELECT * EXCLUDE rn FROM by_acct WHERE rn = 1
)

SELECT
  TOASTORDERS_COUNTRY as country,
  CUSTOMER_SEGMENT,
  COUNT(DISTINCT OPPORTUNITY_ID) as total_opportunities,
  COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISWON = TRUE THEN OPPORTUNITY_ID END) as won,
  COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISCLOSED = TRUE AND NOT OPPORTUNITY_ISWON THEN OPPORTUNITY_ID END) as lost,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISWON = TRUE THEN OPPORTUNITY_ID END) / 
        NULLIF(COUNT(DISTINCT OPPORTUNITY_ID), 0), 1) as win_rate_pct,
  SUM(CASE WHEN MATCH_SOURCE = 'OPP_ID' THEN 1 ELSE 0 END) as direct_match_count,
  SUM(CASE WHEN MATCH_SOURCE = 'ACCOUNT_NEAREST' THEN 1 ELSE 0 END) as account_match_count
FROM unified
WHERE OPPORTUNITY_ISCLOSED = TRUE
GROUP BY TOASTORDERS_COUNTRY, CUSTOMER_SEGMENT
ORDER BY TOASTORDERS_COUNTRY, CUSTOMER_SEGMENT;


-- =============================================================================
-- 2. GROWTH SALES TEAM ANALYSIS (UPSELL SPECIALISTS)
-- =============================================================================

-- Query: international_tables_growth_sales_overall
-- Purpose: Growth Sales team win rates by country
-- Returns: Country, opportunities, calls, won, lost, win rate
-- Note: Growth Sales team is 99% Upsell-focused, small sample sizes

WITH params AS (SELECT 365::int AS days_back),

tables_opps AS (
  SELECT
    o.SALESFORCE_OPPORTUNITYID AS OPPORTUNITY_ID,
    o.SALESFORCE_ACCOUNTID AS ACCOUNT_ID,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.OPPORTUNITY_CLOSE_DATE,
    a.TOASTORDERS_COUNTRY
  FROM TOAST.GTM.OPPORTUNITY o
  INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON o.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
  WHERE o.OPPORTUNITY_SPECIAL_TERMS_PICKLIST ILIKE '%Toast Tables%'
    AND (o.OPPORTUNITY_CLOSE_DATE IS NULL
         OR o.OPPORTUNITY_CLOSE_DATE >= DATEADD(day, -(SELECT days_back FROM params), CURRENT_DATE()))
    AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE')
),

calls AS (
  SELECT
    c.CALL_ID,
    c.SALESFORCE_OPPORTUNITYID AS OPPORTUNITY_ID_FROM_CALL,
    c.SALESFORCE_ACCOUNTID AS ACCOUNT_ID,
    c.CALL_START_TIMESTAMP AS event_date
  FROM TOAST.GTM.CHORUS_CALLS c
  INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON c.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
  LEFT JOIN TOAST.ANALYTICS_CORE.EMPLOYEE_DAILY_DIM e
    ON c.CALL_HOST_EMPLOYEE_ROW_ID = e.EMPLOYEE_ROW_ID
  WHERE c.KEYWORDS_IN_CALL ILIKE '%Toast Tables%'
    AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE')
    AND c.CALL_START_TIMESTAMP >= DATEADD(day, -(SELECT days_back FROM params), CURRENT_DATE())
    AND e.TEAM = 'Growth Sales'  -- GROWTH SALES FILTER
),

by_id AS (
  SELECT
    c.*,
    o.OPPORTUNITY_ID,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.TOASTORDERS_COUNTRY,
    'OPP_ID' AS MATCH_SOURCE
  FROM calls c
  JOIN tables_opps o
    ON c.OPPORTUNITY_ID_FROM_CALL = o.OPPORTUNITY_ID
),

by_acct AS (
  SELECT
    c.*,
    o.OPPORTUNITY_ID,
    o.OPPORTUNITY_ISWON,
    o.OPPORTUNITY_ISCLOSED,
    o.TOASTORDERS_COUNTRY,
    'ACCOUNT_NEAREST' AS MATCH_SOURCE,
    ROW_NUMBER() OVER (
      PARTITION BY c.CALL_ID
      ORDER BY
        CASE WHEN o.OPPORTUNITY_CLOSE_DATE IS NULL THEN 1 ELSE 0 END,
        ABS(DATEDIFF('day', c.event_date, COALESCE(o.OPPORTUNITY_CLOSE_DATE, CURRENT_DATE())))
    ) AS rn
  FROM calls c
  JOIN tables_opps o
    ON o.ACCOUNT_ID = c.ACCOUNT_ID
  WHERE c.OPPORTUNITY_ID_FROM_CALL IS NULL
),

unified AS (
  SELECT * FROM by_id
  UNION ALL
  SELECT * EXCLUDE rn FROM by_acct WHERE rn = 1
)

SELECT
  TOASTORDERS_COUNTRY as country,
  COUNT(DISTINCT OPPORTUNITY_ID) as total_opportunities,
  COUNT(DISTINCT CALL_ID) as total_calls,
  COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISWON = TRUE THEN OPPORTUNITY_ID END) as won,
  COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISCLOSED = TRUE AND NOT OPPORTUNITY_ISWON THEN OPPORTUNITY_ID END) as lost,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN OPPORTUNITY_ISWON = TRUE THEN OPPORTUNITY_ID END) / 
        NULLIF(COUNT(DISTINCT OPPORTUNITY_ID), 0), 1) as win_rate_pct,
  ROUND(1.0 * COUNT(DISTINCT CALL_ID) / NULLIF(COUNT(DISTINCT OPPORTUNITY_ID), 0), 2) as calls_per_opp,
  SUM(CASE WHEN MATCH_SOURCE = 'OPP_ID' THEN 1 ELSE 0 END) as direct_match_count,
  SUM(CASE WHEN MATCH_SOURCE = 'ACCOUNT_NEAREST' THEN 1 ELSE 0 END) as account_match_count
FROM unified
WHERE OPPORTUNITY_ISCLOSED = TRUE
GROUP BY TOASTORDERS_COUNTRY
ORDER BY TOASTORDERS_COUNTRY;


-- =============================================================================
-- 3. CHURN & DOWNSELL ANALYSIS
-- =============================================================================

-- Query: tables_downsell_by_country
-- Purpose: Calculate churn rates by country
-- Returns: Country, won deals, downsells, churn rate

WITH wins AS (
  SELECT
    a.TOASTORDERS_COUNTRY,
    COUNT(DISTINCT o.SALESFORCE_OPPORTUNITYID) as won_deals
  FROM TOAST.GTM.OPPORTUNITY o
  INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON o.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
  INNER JOIN TOAST.GTM.OPPORTUNITY_LINE_ITEM_FACT li
    ON o.SALESFORCE_OPPORTUNITYID = li.SALESFORCE_OPPORTUNITYID
  WHERE o.OPPORTUNITY_ISWON = TRUE
    AND o.OPPORTUNITY_ISCLOSED = TRUE
    AND (li.PRODUCT_SKU IN ('SUB042', 'SUB038', 'SW-TABLES') 
         OR li.MODULE_NAME = 'Toast Tables')
    AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE', 'US')
    AND o.OPPORTUNITY_CLOSE_DATE >= DATEADD(month, -12, CURRENT_DATE())
  GROUP BY a.TOASTORDERS_COUNTRY
),

downsells AS (
  SELECT
    a.TOASTORDERS_COUNTRY,
    COUNT(DISTINCT d.UPSELL_DOWNSELL_OPPORTUNITY_ID) as downsell_count
  FROM TOAST.GTM.UPSELL_DOWNSELL_OPPORTUNITY d
  INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON d.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
  WHERE d.UPSELL_DOWNSELL_TYPE = 'Downsell'
    AND (d.PRODUCT_SKU IN ('SUB042', 'SUB038', 'SW-TABLES')
         OR d.MODULE_NAME = 'Toast Tables')
    AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE', 'US')
    AND d.CLOSE_DATE >= DATEADD(month, -12, CURRENT_DATE())
  GROUP BY a.TOASTORDERS_COUNTRY
)

SELECT
  COALESCE(w.TOASTORDERS_COUNTRY, d.TOASTORDERS_COUNTRY) as country,
  COALESCE(w.won_deals, 0) as won_deals,
  COALESCE(d.downsell_count, 0) as downsells,
  ROUND(100.0 * COALESCE(d.downsell_count, 0) / 
        NULLIF(COALESCE(w.won_deals, 0), 0), 1) as churn_rate_pct
FROM wins w
FULL OUTER JOIN downsells d
  ON w.TOASTORDERS_COUNTRY = d.TOASTORDERS_COUNTRY
ORDER BY country;


-- =============================================================================
-- 4. SUPPORTING QUERIES
-- =============================================================================

-- Query: international_tables_teams
-- Purpose: Show which sales teams are making Tables calls
-- Returns: Team, country, call count, opportunity count

SELECT 
    e.TEAM,
    a.TOASTORDERS_COUNTRY,
    COUNT(DISTINCT c.CALL_ID) as call_count,
    COUNT(DISTINCT c.SALESFORCE_OPPORTUNITYID) as opp_count
FROM TOAST.GTM.CHORUS_CALLS c
INNER JOIN TOAST.ANALYTICS_CORE.ACCOUNT a 
    ON c.SALESFORCE_ACCOUNTID = a.SALESFORCE_ACCOUNTID
LEFT JOIN TOAST.ANALYTICS_CORE.EMPLOYEE_DAILY_DIM e
    ON c.CALL_HOST_EMPLOYEE_ROW_ID = e.EMPLOYEE_ROW_ID
WHERE c.KEYWORDS_IN_CALL ILIKE '%Toast Tables%'
  AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE')
  AND c.CALL_START_TIMESTAMP >= DATEADD(day, -365, CURRENT_DATE())
GROUP BY e.TEAM, a.TOASTORDERS_COUNTRY
ORDER BY a.TOASTORDERS_COUNTRY, call_count DESC;


-- =============================================================================
-- NOTES ON METHODOLOGY
-- =============================================================================

/*
 * Product Identification:
 * - Uses OPPORTUNITY_SPECIAL_TERMS_PICKLIST ILIKE '%Toast Tables%'
 * - This captures opportunities with Tables special pricing/terms
 * - Matches PM's US methodology exactly
 * 
 * Matching Logic:
 * - Primary: Direct match via CHORUS_CALLS.SALESFORCE_OPPORTUNITYID
 * - Fallback: Account-level nearest opportunity by date
 * - Result: 100% direct match rate internationally (no fallback needed)
 * 
 * Deduplication:
 * - COUNT(DISTINCT OPPORTUNITY_ID) ensures each opportunity counted once
 * - Multiple calls to same opportunity don't inflate win rates
 * 
 * Time Period:
 * - Last 365 days from current date
 * - Matches PM's US analysis timeframe
 * 
 * Churn Calculation:
 * - Churn Rate = (Downsells / Won Deals) * 100
 * - >100% means more customers leaving than being added
 * - Calculated over same 12-month period as wins
 */

