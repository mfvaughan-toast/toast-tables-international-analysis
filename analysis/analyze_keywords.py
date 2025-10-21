#!/usr/bin/env python3
"""
Keyword-Based Product Gap Analysis
===================================
Analyzes KEYWORDS_IN_CALL from Chorus data to identify product gap patterns.

⚠️ LIMITATIONS vs Dan's Full Methodology:
- Uses keywords only (no full transcript text)
- Cannot extract context or customer quotes
- Cannot distinguish customer complaints from rep pitches
- Frequency-based only (not validated as legitimate gaps)

This provides directional insights but NOT the gold standard of Dan's approach.
"""

import csv
import json
from collections import defaultdict
from pathlib import Path


# Dan's 5 validated categories (simplified for keyword matching)
DANS_CATEGORIES = {
    'Deposits': ['deposit', 'deposits'],
    'Prepayments': ['prepay', 'prepayment', 'prepaid'],
    'Card on File': ['card on file', 'card hold'],
    'Marketing & Email': ['email marketing', 'sms marketing', 'marketing opt', 'email collection'],
    'Guest Import': ['import guest', 'migrate guest', 'transfer guest', 'import data']
}

# International-specific keywords
INTERNATIONAL_KEYWORDS = {
    'GDPR & Privacy': ['gdpr', 'data protection', 'privacy', 'consent'],
    'SMS & Communication': ['international sms', 'two-way sms', 'sms abroad', 'phone validation'],
    'Cancellation Fees': ['cancellation fee', 'no-show fee', 'no show fee', 'mit'],
    'Payment Integration': ['adyen', 'stripe', 'payment processor'],
    'Competitors': ['opentable', 'resy', 'tock', 'sevenrooms', 'thefork', 'resdiary']
}


def analyze_keywords_csv(csv_files):
    """Analyze keywords from CSV files."""
    
    results = {
        'dans_categories': {},
        'international_keywords': {},
        'summary': {
            'total_calls': 0,
            'total_opportunities': 0,
            'by_country': defaultdict(int),
            'by_deal_type': defaultdict(int)
        }
    }
    
    all_rows = []
    for csv_file in csv_files:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                all_rows.append(row)
                results['summary']['total_calls'] += 1
                results['summary']['by_country'][row.get('COUNTRY', 'Unknown')] += 1
                results['summary']['by_deal_type'][row.get('DEAL_TYPE', 'Unknown')] += 1
    
    # Dedupe by opportunity (count each opportunity once)
    unique_opps = {}
    for row in all_rows:
        opp_id = row.get('OPPORTUNITY_ID', '')
        if opp_id and opp_id not in unique_opps:
            unique_opps[opp_id] = row
    
    results['summary']['total_opportunities'] = len(unique_opps)
    
    print(f"📊 Loaded {results['summary']['total_calls']} calls across {results['summary']['total_opportunities']} opportunities")
    print(f"   - By country: {dict(results['summary']['by_country'])}")
    print(f"   - By deal type: {dict(results['summary']['by_deal_type'])}")
    print()
    
    # Analyze Dan's categories
    print("=" * 80)
    print("ANALYZING DAN'S 5 CATEGORIES (Keyword Frequency Only)")
    print("=" * 80)
    
    for category, keywords in DANS_CATEGORIES.items():
        print(f"\n🔍 {category}")
        
        matches = defaultdict(list)
        opps_with_keyword = set()
        
        for opp_id, row in unique_opps.items():
            keywords_in_call = row.get('KEYWORDS_IN_CALL', '').lower()
            
            for keyword in keywords:
                if keyword.lower() in keywords_in_call:
                    country = row.get('COUNTRY', 'Unknown')
                    deal_type = row.get('DEAL_TYPE', 'Unknown')
                    
                    matches[keyword].append({
                        'opp_id': opp_id,
                        'account': row.get('ACCOUNT_NAME', 'Unknown'),
                        'country': country,
                        'deal_type': deal_type
                    })
                    opps_with_keyword.add(opp_id)
                    break  # Only count once per opportunity
        
        results['dans_categories'][category] = {
            'total_opportunities': len(opps_with_keyword),
            'pct_of_total': round(100.0 * len(opps_with_keyword) / len(unique_opps), 1) if unique_opps else 0,
            'by_country': {},
            'by_deal_type': {},
            'matches': matches
        }
        
        # Count by country/deal type
        for opp_id in opps_with_keyword:
            row = unique_opps[opp_id]
            country = row.get('COUNTRY', 'Unknown')
            deal_type = row.get('DEAL_TYPE', 'Unknown')
            results['dans_categories'][category]['by_country'][country] = \
                results['dans_categories'][category]['by_country'].get(country, 0) + 1
            results['dans_categories'][category]['by_deal_type'][deal_type] = \
                results['dans_categories'][category]['by_deal_type'].get(deal_type, 0) + 1
        
        if len(opps_with_keyword) > 0:
            print(f"   ✅ Found in {len(opps_with_keyword)} opportunities ({results['dans_categories'][category]['pct_of_total']}% of total)")
            print(f"      - By country: {dict(results['dans_categories'][category]['by_country'])}")
            print(f"      - By deal type: {dict(results['dans_categories'][category]['by_deal_type'])}")
        else:
            print(f"   ⚠️  Not mentioned (0 opportunities)")
    
    # Analyze international-specific
    print("\n" + "=" * 80)
    print("ANALYZING INTERNATIONAL-SPECIFIC KEYWORDS")
    print("=" * 80)
    
    for category, keywords in INTERNATIONAL_KEYWORDS.items():
        print(f"\n🔍 {category}")
        
        matches = defaultdict(list)
        opps_with_keyword = set()
        
        for opp_id, row in unique_opps.items():
            keywords_in_call = row.get('KEYWORDS_IN_CALL', '').lower()
            
            for keyword in keywords:
                if keyword.lower() in keywords_in_call:
                    country = row.get('COUNTRY', 'Unknown')
                    deal_type = row.get('DEAL_TYPE', 'Unknown')
                    
                    matches[keyword].append({
                        'opp_id': opp_id,
                        'account': row.get('ACCOUNT_NAME', 'Unknown'),
                        'country': country,
                        'deal_type': deal_type
                    })
                    opps_with_keyword.add(opp_id)
                    break
        
        results['international_keywords'][category] = {
            'total_opportunities': len(opps_with_keyword),
            'pct_of_total': round(100.0 * len(opps_with_keyword) / len(unique_opps), 1) if unique_opps else 0,
            'by_country': {},
            'by_deal_type': {},
            'matches': matches
        }
        
        # Count by country/deal type
        for opp_id in opps_with_keyword:
            row = unique_opps[opp_id]
            country = row.get('COUNTRY', 'Unknown')
            deal_type = row.get('DEAL_TYPE', 'Unknown')
            results['international_keywords'][category]['by_country'][country] = \
                results['international_keywords'][category]['by_country'].get(country, 0) + 1
            results['international_keywords'][category]['by_deal_type'][deal_type] = \
                results['international_keywords'][category]['by_deal_type'].get(deal_type, 0) + 1
        
        if len(opps_with_keyword) > 0:
            print(f"   ✅ Found in {len(opps_with_keyword)} opportunities ({results['international_keywords'][category]['pct_of_total']}% of total)")
            print(f"      - By country: {dict(results['international_keywords'][category]['by_country'])}")
            print(f"      - By deal type: {dict(results['international_keywords'][category]['by_deal_type'])}")
        else:
            print(f"   ⚠️  Not mentioned (0 opportunities)")
    
    return results


def generate_markdown_report(results, output_path):
    """Generate markdown report with disclaimers."""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Tables International: Keyword-Based Product Gap Analysis\n\n")
        
        f.write("## ⚠️ CRITICAL LIMITATIONS\n\n")
        f.write("**This analysis uses KEYWORDS_IN_CALL only, NOT full transcripts.**\n\n")
        f.write("### What This Analysis CAN Do:\n")
        f.write("- ✅ Show topic frequency (how often keywords mentioned)\n")
        f.write("- ✅ Identify patterns across countries/deal types\n")
        f.write("- ✅ Provide directional insights\n\n")
        
        f.write("### What This Analysis CANNOT Do (vs Dan's Full Methodology):\n")
        f.write("- ❌ **Distinguish customer complaints from rep pitches** (CRITICAL)\n")
        f.write("- ❌ **Extract customer quotes** (no context available)\n")
        f.write("- ❌ **Validate legitimacy** (can't read surrounding text)\n")
        f.write("- ❌ **Provide strategic insights** without manual validation\n\n")
        
        f.write("**⚠️ These results require manual validation by listening to actual Chorus calls to determine if mentions are customer complaints or rep explanations.**\n\n")
        f.write("---\n\n")
        
        f.write("## Summary\n\n")
        f.write(f"- **Total Calls Analyzed**: {results['summary']['total_calls']}\n")
        f.write(f"- **Unique Opportunities**: {results['summary']['total_opportunities']}\n")
        f.write(f"- **By Country**: {dict(results['summary']['by_country'])}\n")
        f.write(f"- **By Deal Type**: {dict(results['summary']['by_deal_type'])}\n\n")
        
        f.write("---\n\n")
        f.write("## Dan's 5 Validated Categories\n\n")
        
        for category, data in results['dans_categories'].items():
            f.write(f"### {category}\n\n")
            f.write(f"- **Opportunities Mentioning**: {data['total_opportunities']} ({data['pct_of_total']}% of total)\n")
            f.write(f"- **By Country**: {dict(data['by_country'])}\n")
            f.write(f"- **By Deal Type**: {dict(data['by_deal_type'])}\n\n")
            
            if data['total_opportunities'] == 0:
                f.write("⚠️ No mentions found - keyword may not be used in Chorus data.\n\n")
        
        f.write("---\n\n")
        f.write("## International-Specific Keywords\n\n")
        
        for category, data in results['international_keywords'].items():
            f.write(f"### {category}\n\n")
            f.write(f"- **Opportunities Mentioning**: {data['total_opportunities']} ({data['pct_of_total']}% of total)\n")
            f.write(f"- **By Country**: {dict(data['by_country'])}\n")
            f.write(f"- **By Deal Type**: {dict(data['by_deal_type'])}\n\n")
            
            if data['total_opportunities'] == 0:
                f.write("⚠️ No mentions found.\n\n")
        
        f.write("---\n\n")
        f.write("## Next Steps for Full Analysis\n\n")
        f.write("To get Dan's full validated methodology:\n\n")
        f.write("1. **Export transcripts from Chorus UI** for these opportunities\n")
        f.write("2. **Run full transcript analysis** with context extraction\n")
        f.write("3. **Manually validate** customer complaints vs rep explanations\n")
        f.write("4. **Extract customer quotes** for roadmap prioritization\n\n")


if __name__ == '__main__':
    print("=" * 80)
    print("TABLES INTERNATIONAL - KEYWORD-BASED PRODUCT GAP ANALYSIS")
    print("(LIMITED VERSION - See disclaimers)")
    print("=" * 80)
    print()
    
    # Find CSV files
    csv_dir = Path(__file__).parent
    csv_files = list(csv_dir.glob('../scripts/snowflake/*lost_deals_keywords*.csv')) + \
                list(csv_dir.glob('../scripts/snowflake/*churn_keywords*.csv'))
    
    # Also check current directory
    csv_files += [
        Path('/Users/mvaughan/Documents/Code/scripts/snowflake/international_tables_lost_deals_keywords_20251021_074719.csv'),
        Path('/Users/mvaughan/Documents/Code/scripts/snowflake/international_tables_churn_keywords_20251021_095840.csv')
    ]
    
    csv_files = [f for f in csv_files if f.exists()]
    
    if not csv_files:
        print("❌ No CSV files found. Please run queries first:")
        print("   - international_tables_lost_deals_keywords")
        print("   - international_tables_churn_keywords")
        exit(1)
    
    print(f"📁 Found {len(csv_files)} CSV files:")
    for f in csv_files:
        print(f"   - {f.name}")
    print()
    
    # Run analysis
    results = analyze_keywords_csv(csv_files)
    
    # Save results
    output_dir = Path(__file__).parent
    output_json = output_dir / 'keyword_analysis_results.json'
    output_report = output_dir / 'KEYWORD_ANALYSIS_REPORT.md'
    
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\n✅ Saved detailed results to {output_json}")
    
    # Generate report
    generate_markdown_report(results, output_report)
    print(f"✅ Saved report to {output_report}")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)
    print("\n⚠️  REMINDER: This is frequency analysis only. Results require manual")
    print("   validation by listening to Chorus calls to determine if mentions are")
    print("   customer complaints or rep explanations.")

