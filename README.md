# Toast Tables: International Markets Analysis

**Comprehensive analysis of Toast Tables performance in Canada, UK, and Ireland**

**Date:** October 20, 2025  
**Analysis Team:** Toast Product Management

---

## ⚠️ **Scope: Chorus Sales Calls Analysis**

**This analysis covers opportunities where:**
1. ✅ Toast Tables was **mentioned in a recorded Chorus sales call**
2. ✅ Toast Tables was **actually quoted** (appears in SPECIAL_TERMS_PICKLIST)
3. ✅ Opportunity **closed** (won or lost) in last 12 months

**This is NOT a comprehensive product win rate.** This measures **sales effectiveness when Tables is actively discussed** in recorded calls with prospects/customers.

**Why Chorus data?** Provides context on how Tables is being positioned, competitor mentions, objections, and sales messaging effectiveness.

---

## 🎯 Executive Summary

### Key Findings

| Metric | International | US Baseline | Difference |
|--------|--------------|-------------|------------|
| **Overall Win Rate** | **87.5%** | 78.4% | **+9.5pp** ✅ |
| **New Business Win Rate** | **97.7%** | N/A | Nearly automatic 🔥 |
| **Upsell Win Rate** | **78.3%** | 78.4% | Matches US |
| **Churn Rate** | **137.4%** | 191.5% | **-54pp** (but still high 🚨) |

### The Story in Three Points

1. **🔥 New Business is Exceptional** - When Tables is pitched to Switchers or NROs, it converts at 97.7% (nearly automatic)

2. **⚠️ Upsell is Challenging** - Selling Tables to existing customers is harder (78.3% win rate, -19pp vs new business)

3. **🚨 Churn is the Real Problem** - Despite strong win rates, Tables loses more customers than it gains (137% churn rate)

---

## 📊 Performance by Country

### Canada (Largest Market)
- **397 opportunities**, **86.6% win rate** (+8.6pp vs US)
- **52% New Business** (97.2% win rate) + **48% Upsell** (75.3% win rate)
- **141.3% churn** (better than US, but still problematic)
- Field Sales + Inside Sales driving new business success

### United Kingdom (Highest Win Rate)
- **174 opportunities**, **89.7% win rate** (+11.7pp vs US)
- **42% New Business** (98.6% win rate) + **58% Upsell** (83.2% win rate)
- **128.8% churn** (best retention internationally)
- UK Upsell outperforms Canada by +7.9pp

### Ireland (Too Small for Analysis)
- **7 opportunities**, **85.7% win rate**
- Sample size too small for strategic decisions

---

## 📁 Documentation

### Quick Start
1. **[Executive Summary](docs/EXECUTIVE_SUMMARY.md)** - 5-minute overview for leadership
2. **[Comprehensive Analysis](docs/COMPREHENSIVE_ANALYSIS.md)** - 30-page deep dive with all findings
3. **[SQL Queries](queries/)** - All queries used for analysis

### Deep Dives
- **[Net Customer Growth Analysis](docs/NET_CUSTOMER_GROWTH_ANALYSIS.md)** - **NEW!** Attach rate net of churn - are we actually growing? (**Spoiler:** Yes! +111 net intl customers vs -2,477 US)
- **[Growth Sales Analysis](docs/COMPREHENSIVE_ANALYSIS.md#growth-sales-team-analysis)** - Upsell specialist team performance
- **[Churn Analysis](docs/COMPREHENSIVE_ANALYSIS.md#churn--downsell-analysis)** - Why Tables loses customers despite strong sales
- **[Customer Voice Analysis](docs/COMPREHENSIVE_ANALYSIS.md#customer-voice-product-gap-analysis-from-keywords)** - Product gap frequency analysis from Chorus keywords (**⚠️ Keyword-only, see limitations**)
- **[Methodology](docs/COMPREHENSIVE_ANALYSIS.md#methodology-documentation)** - How this analysis was conducted

---

## 🔍 Methodology

### Data Sources
- **Salesforce Opportunities** - `TOAST.GTM.OPPORTUNITY`
- **Chorus Sales Calls** - `TOAST.GTM.CHORUS_CALLS`
- **Account Data** - `TOAST.ANALYTICS_CORE.ACCOUNT`
- **Churn Data** - `TOAST.GTM.UPSELL_DOWNSELL_OPPORTUNITY`

### Scope
- **Time Period:** Last 12 months (October 2024 - October 2025)
- **Markets:** Canada, United Kingdom, Ireland
- **Opportunities:** Only those with recorded Chorus sales calls mentioning Tables
- **Product ID:** `OPPORTUNITY_SPECIAL_TERMS_PICKLIST ILIKE '%Toast Tables%'`

### Key Filters
```sql
-- Base filter
WHERE c.KEYWORDS_IN_CALL ILIKE '%Toast Tables%'
  AND o.OPPORTUNITY_SPECIAL_TERMS_PICKLIST ILIKE '%Toast Tables%'
  AND a.TOASTORDERS_COUNTRY IN ('CA', 'GB', 'IE')
  AND c.CALL_START_TIMESTAMP >= DATEADD(day, -365, CURRENT_DATE())
```

**Matches PM's US methodology** for apples-to-apples comparison.

---

## 💡 Strategic Recommendations

### Priority 1: Fix Churn (Critical)
**Problem:** 137% churn rate = net negative growth despite 87% win rate

**Actions:**
- Pull churned customer Chorus calls to identify objection patterns
- Segment churn by customer type (Switcher vs NRO vs Upsell)
- Interview Success/Support teams about common churn triggers
- Build "at-risk customer" detection and intervention strategies

**Goal:** Reduce churn below 50% before scaling sales

---

### Priority 2: Scale New Business (High ROI)
**Opportunity:** 97.7% win rate = nearly automatic conversion

**Actions:**
- Document "New Business Tables Playbook" from Field Sales + Inside Sales
- Make Tables "standard" in all new business quotes (vs optional)
- Hire/train more new business reps (Field Sales, Inside Sales)

**Goal:** 2x new business volume (280 → 560 opportunities)

---

### Priority 3: Fix Upsell Motion (Medium ROI)
**Problem:** 78.3% win rate, 47% more calls required, likely higher churn

**Actions:**
- Pull lost Upsell Chorus transcripts (47 Canada + 17 UK lost deals)
- Learn from UK Upsell playbook (83.2% vs Canada's 75.3%)
- Improve qualification (don't pitch customers who won't buy)
- Enhance value prop for existing customers

**Goal:** Raise Upsell win rate to 85%+

---

### Priority 4: Learn from UK (Strategic)
**Opportunity:** UK outperforms Canada in both Upsell (+7.9pp) and retention (-12.5pp churn)

**Actions:**
- Interview UK sales team about their Upsell approach
- Compare UK vs Canada customer profiles
- Identify why UK retention is better
- Apply UK best practices to Canada

**Goal:** Bring Canada Upsell and churn to UK levels

---

## 📋 Immediate Next Steps

### This Week
1. ✅ Review findings with Tables product team
2. 📞 Pull lost Upsell Chorus transcripts (47 CA + 17 UK)
3. 🎤 Interview Growth Sales reps about objections
4. 📊 Pull churned customer Chorus calls

### Next 2 Weeks
5. 🔍 Compare to US segment mix (is US also 50% Upsell?)
6. 💰 Pricing analysis across CA/UK/US
7. 📈 Product usage analysis for churned customers
8. 🗺️ Roadmap prioritization (retention features)

### Next Month
9. 📚 Build "New Business Tables Playbook" (97.7% win rate!)
10. 📚 Build "UK Upsell Playbook" (83.2% win rate)
11. 🎯 Expand competitive analysis (TheFork, ResDiary, SevenRooms)
12. 🛡️ Build "at-risk customer" detection system

---

## 🚀 Running the Analysis

### Prerequisites
- Snowflake access with Toast data warehouse
- Okta SSO authentication
- Python 3.7+ with `snowflake-connector-python` and `pandas`

### Quick Start
```bash
# Clone the repo
git clone [your-repo-url]
cd tables-international-analysis

# Install dependencies (if running queries)
pip install 'snowflake-connector-python[secure-local-storage]' pandas

# Run a query
cd queries
python3 run_query.py international_tables_pm_methodology_overall
```

See [queries/README.md](queries/README.md) for detailed query documentation.

---

## 📊 Sample Results

### Overall Win Rates
```
COUNTRY  OPPORTUNITIES  WON  LOST  WIN_RATE_PCT
     CA           397  344    53         86.6%
     GB           174  156    18         89.7%
     IE             7    6     1         85.7%
```

### Segment Breakdown (Canada)
```
CUSTOMER_SEGMENT  OPPORTUNITIES  WIN_RATE_PCT
        Switcher           166         97.0%
             NRO            41         97.6%
          Upsell           190         75.3%
```

### Churn Analysis
```
COUNTRY  WON_DEALS  DOWNSELLS  CHURN_RATE
     CA        344        486      141.3%
     GB        156        201      128.8%
     IE          6          8      133.3%
```

---

## 🤝 Contributing

This analysis was created for internal Toast PM use. For questions or to request updates:
- **Contact:** Toast Tables Product Team

---

## 📄 License

Internal Toast analysis - Not for external distribution

---

## 🔗 Related Resources

- **Toast Tables Roadmap** - Internal product roadmap
- **US Baseline Analysis** - Dan's original US Tables analysis
- **Snowflake PM Guide** - `ToastProductHub/_shared/tools/snowflake-pm-guide.md`

---

**Last Updated:** October 20, 2025  
**Version:** 1.0

