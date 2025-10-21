# Transcript Product Gap Analysis

This directory contains tools for analyzing Chorus call transcripts to identify product gaps using Dan's validated methodology.

## Prerequisites

- Snowflake access with Toast VPN
- Python 3.7+
- CSV exports from Snowflake queries

## Running the Analysis

### Step 1: Pull Transcripts from Snowflake

The queries are defined in `/Users/mvaughan/Documents/Code/scripts/snowflake/queries.py`:

1. **Lost Deals Transcripts**: `international_tables_lost_deals_transcripts`
   - Pulls all Chorus calls for 72 lost international Tables opportunities
   - Exports: TRANSCRIPT_TEXT, CALL_ID, OPPORTUNITY_ID, ACCOUNT_NAME, COUNTRY, etc.

2. **Churned Customer Transcripts**: `international_tables_churn_transcripts`
   - Pulls Chorus calls for accounts that churned Tables (695 downsells)
   - Captures calls that occurred BEFORE the churn event
   - Exports: TRANSCRIPT_TEXT, DOWNSELL_DATE, DOWNSELL_REASON, etc.

**How to run:**

```bash
# Option 1: Run via Snowflake UI
# 1. Connect to Snowflake with VPN
# 2. Open query from queries.py
# 3. Execute and export as CSV

# Option 2: Run via Python (if you have snowflake connector)
cd /Users/mvaughan/Documents/Code/scripts/snowflake
python3 run_query.py international_tables_lost_deals_transcripts --output lost_deals.csv
python3 run_query.py international_tables_churn_transcripts --output churn.csv
```

### Step 2: Combine CSVs (if needed)

If you pulled lost deals and churn separately:

```bash
# Ensure both CSVs have same columns and merge
cat lost_deals.csv > combined_transcripts.csv
tail -n +2 churn.csv >> combined_transcripts.csv  # Skip header
```

### Step 3: Run Transcript Analysis

```bash
cd /Users/mvaughan/Documents/Code/tables-international-analysis/analysis

python3 analyze_transcripts.py \
  --input combined_transcripts.csv \
  --output-json results.json \
  --output-report report.md
```

**Expected output:**
- `results.json` - Detailed JSON with all matches, contexts, and metadata
- `report.md` - Human-readable markdown report with quotes

### Step 4: Review Results

The analysis will:
1. Apply Dan's 5 validated categories (Deposits, Prepayments, Card on File, Marketing Opt-in, Guest Imports)
2. Check international-specific gaps (GDPR, SMS, Cancellation Fees, etc.)
3. Filter out rep explanations (only include customer complaints)
4. Extract 3-5 representative quotes per category
5. Break down by country (CA, UK, IE) and deal type (Lost vs Churned)

## Methodology

See `../docs/TRANSCRIPT_ANALYSIS_METHODOLOGY.md` for complete details on:
- Keyword lists (validated in US analysis)
- Filtering logic (customer complaints vs rep explanations)
- Context extraction (200-character window)
- Validation criteria

## Expected Results

Based on 72 lost deals + churned customer transcripts:

| Category | Expected Deals | Notes |
|----------|---------------|-------|
| **Deposits** | 20-25 | Customers saying "we need deposits" |
| **Prepayments** | 15-20 | Pre-payment for special menus |
| **Card on File** | 10-15 | Credit card holds |
| **Marketing Opt-in** | 15-20 | Email/SMS consent collection |
| **Guest Imports** | 10-15 | Migrate from OpenTable/competitors |
| **GDPR** | 10+ (if intl-specific) | EU data protection compliance |
| **Cancellation Fees** | 10+ (if intl-specific) | No-show fees, MIT |

**Total**: ~70-95 deals with legitimate product gaps (out of ~72-767 total transcripts)

## Troubleshooting

### "No transcripts found"
- Check that CSV has `TRANSCRIPT_TEXT` column
- Verify transcripts aren't empty (NULL or "")
- Ensure you're filtering for international countries (CA, GB, IE)

### "All matches filtered out"
- This is expected! Dan's methodology is strict
- Rep explanations are excluded (e.g., "we have deposits")
- Only customer complaints/requests included
- Review `results.json` to see why matches were excluded

### "Low match counts"
- Could indicate:
  - Product gaps are less prevalent internationally
  - Different terminology used (e.g., "reservations" vs "tables")
  - Sales reps aren't discussing missing features
- This is valuable data - document the finding!

## Limitations

1. **Transcript Availability**: Not all calls have transcripts
2. **Data Retention**: Churned customer calls may be deleted (GDPR)
3. **Call Coverage**: Analysis limited to Chorus-recorded calls only
4. **Keyword Coverage**: May miss gaps discussed with different terminology
5. **Manual Validation**: Some matches require human judgment

## Output Integration

After running analysis:

1. Review `report.md` for key findings
2. Extract representative quotes for documentation
3. Update `../docs/COMPREHENSIVE_ANALYSIS.md` with findings
4. Add section to Executive Summary with top 3 gaps
5. Compare to "known product gaps" section to validate hypotheses

## Questions?

- **Methodology questions**: See `TRANSCRIPT_ANALYSIS_METHODOLOGY.md`
- **Query issues**: Check `/Users/mvaughan/Documents/Code/scripts/snowflake/queries.py`
- **Python errors**: Ensure Python 3.7+ and CSV module available

