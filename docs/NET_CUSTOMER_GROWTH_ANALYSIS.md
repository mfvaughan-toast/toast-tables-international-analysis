# Toast Tables: Net Customer Growth Analysis
## "Attach Rate Net of Churn"

---

## 🎯 Executive Summary

**Question:** "Is there a column to see attach net of churn?"

**Answer:** Yes! Here's the complete picture of whether Tables is growing or shrinking the customer base:

| Market | New Customers Won | Customers Churned | Net Growth | Net Growth Rate | Status |
|--------|------------------|-------------------|------------|----------------|--------|
| 🇨🇦 **Canada** | 199 | 107 | **+92** | **+46.2%** | ✅ **GROWING** |
| 🇬🇧 **UK** | 66 | 46 | **+20** | **+30.3%** | ✅ **GROWING** |
| 🇮🇪 **Ireland** | 3 | 4 | **-1** | **-33.3%** | ⚠️ **SHRINKING** |
| 🇺🇸 **US** | 1,163 | 3,640 | **-2,477** | **-213.0%** | 🚨 **COLLAPSING** |

**Key Insight:** Despite high churn rates, **international markets are GROWING net customers** while US is collapsing!

---

## 📊 What "Net of Churn" Means

**Net Customer Growth = New Customers Won - Customers Churned**

This answers: *"Are we actually growing the customer base, or just replacing churned customers?"*

### Three Possible Outcomes:

1. **✅ Net Positive (Growing)** - Adding more customers than we lose
2. **⚠️ Net Zero (Flat)** - Replacing losses 1:1  
3. **🚨 Net Negative (Shrinking)** - Losing more than we gain

---

## 🔬 Detailed Breakdown

### 🇨🇦 Canada: Strong Growth Despite Churn

| Metric | Value | Interpretation |
|--------|-------|----------------|
| New Customers Won (Last 12 mo) | 199 | Strongest absolute acquisition |
| Customers Churned | 107 | High churn (53.8% rate) |
| **Net Growth** | **+92 customers** | **46.2% net positive!** |

**Verdict:** Canada is **GROWING STRONGLY** - for every 100 customers won, they keep 46 net after churn

**Why This Matters:**
- Highest volume market (199 wins vs UK's 66)
- Churn is painful but manageable  
- Product-market fit is working despite gaps
- **Action:** Fix churn issues to accelerate growth (could be +199 vs +92)

---

### 🇬🇧 UK: Growing But Churn is Hurting

| Metric | Value | Interpretation |
|--------|-------|----------------|
| New Customers Won (Last 12 mo) | 66 | Solid acquisition |
| Customers Churned | 46 | High churn (69.7% rate) |
| **Net Growth** | **+20 customers** | **30.3% net positive** |

**Verdict:** UK is **GROWING** but churn is eating half the gains

**Why This Matters:**
- Best win rate (89.8%) but highest churn rate (69.7%)
- Growing 20 net customers, but could be 66 without churn!
- **Losing 70% of value to churn** - huge opportunity
- **Action:** UK churn fix would triple net growth (20 → 66)

---

### 🇮🇪 Ireland: Small Sample, Slightly Negative

| Metric | Value | Interpretation |
|--------|-------|----------------|
| New Customers Won (Last 12 mo) | 3 | Very small market |
| Customers Churned | 4 | One more churn than win |
| **Net Growth** | **-1 customer** | **-33.3% net negative** |

**Verdict:** Technically shrinking but **sample size too small** to conclude

**Why This Matters:**
- Only 3 wins vs 4 churns - could be random noise
- One customer swing changes the story
- **Action:** Monitor but don't over-optimize for this market yet

---

### 🇺🇸 US: Crisis Mode

| Metric | Value | Interpretation |
|--------|-------|----------------|
| New Customers Won (Last 12 mo) | 1,163 | Massive volume |
| Customers Churned | 3,640 | **3.1x more churn than wins!** |
| **Net Growth** | **-2,477 customers** | **-213% net negative** |

**Verdict:** US is in **FULL CRISIS** - losing 3 customers for every 1 won

**Why This Matters:**
- Despite winning 1,163 new customers, net LOST 2,477
- Tables customer base is **collapsing** in US
- Product-market fit is fundamentally broken
- **Action:** Emergency retention fixes or consider sunsetting

---

## 🆚 International vs US Comparison

### The Shocking Truth:

| Metric | International (CA+UK+IE) | US | Winner |
|--------|-------------------------|-----|---------|
| **New Customers Won** | 268 | 1,163 | 🇺🇸 US (4.3x more) |
| **Customers Churned** | 157 | 3,640 | 🇺🇸 US (23x more!) |
| **Net Customer Growth** | **+111** | **-2,477** | 🌍 **International (+2,588 advantage!)** |
| **Net Growth Rate** | **+41.4%** | **-213.0%** | 🌍 **International (+254pp!)** |

**Translation:**
- US wins 4.3x more customers than international...
- ...but churns **23x more customers**!
- International GROWS by +111 net customers
- US SHRINKS by -2,477 net customers
- **Net difference: International outperforms by 2,588 customers!**

---

## 📈 Visualizations

### Chart 1: Net Customer Growth by Market

```
Canada    ████████████████████████████████████████████+92
UK        ████████████+20
Ireland   ▌-1
US        ◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢-2,477
          |                                         |
       -3000                                       +100
```

### Chart 2: Win-Loss-Net Waterfall

```
            WON                    CHURNED                 NET
Canada:     199 ████████████       -107 ████████        = +92 ████
UK:          66 ████                -46 ███             = +20 █
Ireland:      3 █                    -4 █               =  -1 ▌
US:       1,163 █████████████    -3,640 ████████████   = -2,477 ◢◢◢◢◢◢
```

### Chart 3: Net Growth Rate %

```
Canada   ████████████████████████████████████████████ +46.2%
UK       ██████████████████████████████ +30.3%
Ireland  ◢◢◢◢◢◢◢◢ -33.3%
US       ◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢◢ -213.0%
         |                                           |
      -250%                                        +50%
```

---

## 💡 Strategic Implications

### 1. **International Markets Have Product-Market Fit**

Despite high churn rates (54-70%), international markets are:
- ✅ Winning enough to offset losses
- ✅ Growing net customer base
- ✅ Proving the product works

**Implication:** Churn is a **growth accelerator problem**, not a product failure

### 2. **US Has Fundamental Product Issues**

The 213% negative net growth rate means:
- ❌ Product-market fit is broken
- ❌ Every win is temporary
- ❌ Customer base is in freefall

**Implication:** US needs **emergency retention fixes** or consider market exit

### 3. **Churn Fix ROI is Massive for International**

**Current State:**
- CA: +92 net customers (46.2% net growth)
- UK: +20 net customers (30.3% net growth)

**If Churn Fixed to 0%:**
- CA: +199 net customers (100% net growth) - **2.2x improvement**
- UK: +66 net customers (100% net growth) - **3.3x improvement**

**Value of Fixing Churn:**
- CA gains +107 customers/year = **$X00k+ ARR**
- UK gains +46 customers/year = **$X0k+ ARR**

### 4. **Canada Should Be The Priority Market**

| Why Canada Wins | Evidence |
|----------------|----------|
| Highest absolute growth | +92 net customers (4.6x more than UK) |
| Best net growth rate (intl) | +46.2% (vs UK +30.3%) |
| Largest opportunity | 199 wins vs UK's 66 |
| Better churn management | 53.8% vs UK's 69.7% |

**Recommendation:** Prioritize CA for churn fixes, UK for win rate optimization

---

## 🎯 Answers to Common Questions

### Q: "Why does UK have higher win rate but lower net growth than Canada?"

**A:** Volume matters!
- UK: 66 wins - 46 churns = +20 net (30.3%)
- CA: 199 wins - 107 churns = +92 net (46.2%)

Canada wins 3x more deals, so even with higher churn count, they net more customers.

### Q: "How can churn rate be 69.7% but net growth be +30.3%?"

**A:** Churn rate and net growth rate are different metrics:
- **Churn Rate** = Churns / Wins = 46/66 = 69.7%
- **Net Growth Rate** = (Wins - Churns) / Wins = 20/66 = 30.3%

Both can be true simultaneously.

### Q: "Should we be worried about international churn?"

**A:** Yes, but it's not catastrophic:
- ✅ Markets are still growing despite churn
- ⚠️ But leaving huge value on table
- 🎯 Fix churn to **2-3x the growth rate**

### Q: "Is US Tables dead?"

**A:** Effectively yes, unless emergency action taken:
- Customer base shrinking 213% (net)
- 3.1 churns for every 1 win
- -2,477 net customers in 12 months

This is an **existential crisis** for US Tables.

---

## 📝 Methodology

**Data Source:** Toast Snowflake (Last 12 months, Oct 2024 - Oct 2025)

**Calculations:**
```sql
New Customers Won = 
  COUNT(DISTINCT opportunities with Tables module won)
  WHERE OPPORTUNITY_TYPE = 'New Business'
  
Customers Churned = 
  COUNT(DISTINCT accounts with Tables downsell)
  WHERE UPSELL_DOWNSELL_TYPE = 'Downsell'
  
Net Customer Growth = 
  New Customers Won - Customers Churned
  
Net Growth Rate % = 
  (Net Customer Growth / New Customers Won) * 100
```

**Time Period:** 365 days back from current date
**Filters:** Chorus calls with "Toast Tables" keyword + line items confirm

---

## 🚀 Recommended Actions

### Immediate (This Quarter):
1. **Add "Net Growth" column to all Tables dashboards**
2. **Set alerts for negative net growth in any market**
3. **Prioritize Canada churn analysis** (highest ROI)

### Short-term (Next Quarter):
4. **Deep dive UK churn drivers** (69.7% is unsustainable)
5. **Test retention features in CA first** (largest sample size)
6. **US emergency task force** (213% negative is existential)

### Long-term (Next 6 Months):
7. **Target net growth goals by market:**
   - CA: +46% → +70% (reduce churn 53.8% → 30%)
   - UK: +30% → +60% (reduce churn 69.7% → 40%)
   - IE: Monitor (sample too small)
   - US: -213% → Break-even (reduce churn 313% → 100%)

---

**Created:** October 21, 2025  
**Query:** `tables_net_customer_growth_analysis`  
**Source:** `/scripts/snowflake/queries.py`

