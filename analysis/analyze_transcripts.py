#!/usr/bin/env python3
"""
Transcript Product Gap Analysis
================================
Analyzes Chorus call transcripts to identify product gaps using validated methodology.

Based on Dan's methodology from METHODOLOGY_TRANSFER_DOCUMENT.md:
- Strict filtering: customer complaints vs rep explanations
- Validated keyword lists for 5 categories
- Context extraction (200-char window)
- International-specific gap detection

Usage:
    python3 analyze_transcripts.py --input lost_deals.csv --output analysis_results.json
"""

import csv
import json
import re
from collections import defaultdict
from typing import Dict, List, Tuple, Optional


# ============================================================================
# DAN'S VALIDATED KEYWORD LISTS (DO NOT MODIFY)
# ============================================================================

DANS_CATEGORIES = {
    'Deposits': [
        'deposit', 'deposits', 'reservation deposit', 'booking deposit',
        'hold deposit', 'security deposit', 'advance deposit'
    ],
    'Prepayments': [
        'prepay', 'prepayment', 'prepaid', 'pay in advance',
        'advance payment', 'pre-pay', 'pre-payment'
    ],
    'Card on File': [
        'card on file', 'credit card hold', 'card hold', 'hold card',
        'store card', 'save card', 'card information'
    ],
    'Marketing Opt-in': [
        'email marketing', 'sms marketing', 'marketing opt-in', 'collect emails',
        'email collection', 'sms collection', 'marketing consent', 'opt-in'
    ],
    'Guest Imports': [
        'import guests', 'import customer data', 'migrate guests', 'bring over guests',
        'transfer guests', 'import data', 'migrate data', 'data migration'
    ]
}

# International-specific keywords to explore (add as categories if >10 deals)
INTERNATIONAL_KEYWORDS = {
    'GDPR & Data Protection': [
        'gdpr', 'data protection', 'consent', 'privacy', 'data privacy'
    ],
    'International SMS': [
        'international sms', 'two-way sms', 'two way messaging', 
        'phone validation', 'international phone', 'sms abroad'
    ],
    'Cancellation Fees': [
        'cancellation fee', 'no-show fee', 'no show fee', 'charge for cancellation',
        'mit', 'merchant initiated transaction', 'penalty fee'
    ],
    'Payment Processors': [
        'adyen', 'stripe', 'payment processor', 'payment integration',
        'payment provider'
    ],
    'Host App': [
        'laptop', 'web-based', 'host app', 'browser', 'desktop app',
        'mac app', 'windows app'
    ],
    'Post-Dining Features': [
        'post-dining survey', 'guest tags', 'guest preferences',
        'guest notes', 'customer preferences', 'diner preferences'
    ]
}

# ============================================================================
# FILTERING LOGIC (CRITICAL - FROM DAN'S METHODOLOGY)
# ============================================================================

# EXCLUDE if rep is explaining existing features
REP_EXPLANATIONS = [
    'we have', 'we offer', 'toast has', 'toast offers',
    'toast provides', 'you can use', 'we can do',
    'is available', 'is included', 'comes with',
    'we support', 'you get', 'it includes'
]

# INCLUDE if customer is complaining or asking for missing functionality
CUSTOMER_REQUESTS = [
    'we need', 'we want', 'we require', "we can't", "we don't have",
    'do you have', 'does toast have', 'can you', 'is there a way',
    "we're looking for", 'we need to be able to', "we can't do",
    'missing', 'not available', "don't support", "doesn't support",
    'would like', 'wish you had', 'hoping for', "we'd need"
]


def extract_context(transcript: str, keyword: str, window: int = 200) -> str:
    """
    Extracts context around a keyword for analysis.
    
    Args:
        transcript: Full call transcript
        keyword: Keyword to search for
        window: Character window around keyword (default 200)
        
    Returns:
        Context string or empty if keyword not found
    """
    if not transcript:
        return ""
    
    transcript_lower = transcript.lower()
    keyword_lower = keyword.lower()
    
    # Find all occurrences
    start = 0
    contexts = []
    
    while True:
        idx = transcript_lower.find(keyword_lower, start)
        if idx == -1:
            break
            
        # Extract context window
        context_start = max(0, idx - window)
        context_end = min(len(transcript), idx + len(keyword) + window)
        context = transcript[context_start:context_end]
        
        # Clean up context
        context = context.strip()
        if context_start > 0:
            context = "..." + context
        if context_end < len(transcript):
            context = context + "..."
            
        contexts.append(context)
        start = idx + 1
    
    return " | ".join(contexts) if contexts else ""


def is_legitimate_gap(transcript: str, keyword: str) -> Tuple[bool, str]:
    """
    Determines if a mention represents a legitimate product gap.
    Returns True only for customer complaints/requests about missing functionality.
    
    Args:
        transcript: Full call transcript
        keyword: Keyword being analyzed
        
    Returns:
        Tuple of (is_legitimate: bool, reason: str)
    """
    context = extract_context(transcript, keyword, window=200)
    
    if not context:
        return False, "Keyword not found in transcript"
    
    context_lower = context.lower()
    
    # EXCLUDE if rep is explaining existing features
    for rep_word in REP_EXPLANATIONS:
        if rep_word in context_lower:
            return False, f"Rep explanation detected: '{rep_word}'"
    
    # INCLUDE if customer is complaining or asking for missing functionality
    for customer_word in CUSTOMER_REQUESTS:
        if customer_word in context_lower:
            return True, f"Customer request detected: '{customer_word}'"
    
    # Default: exclude (better to be conservative)
    return False, "No clear customer complaint/request pattern"


def analyze_transcripts(input_csv: str) -> Dict:
    """
    Analyzes transcripts from CSV and identifies product gaps.
    
    Args:
        input_csv: Path to CSV with TRANSCRIPT_TEXT column
        
    Returns:
        Dictionary with analysis results
    """
    results = {
        'dans_categories': {},
        'international_specific': {},
        'summary': {
            'total_transcripts': 0,
            'transcripts_by_country': defaultdict(int),
            'transcripts_by_deal_type': defaultdict(int)
        },
        'representative_quotes': {}
    }
    
    # Read transcripts
    transcripts = []
    with open(input_csv, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            transcripts.append(row)
            results['summary']['total_transcripts'] += 1
            results['summary']['transcripts_by_country'][row.get('COUNTRY', 'Unknown')] += 1
            results['summary']['transcripts_by_deal_type'][row.get('DEAL_TYPE', 'Unknown')] += 1
    
    print(f"📊 Loaded {len(transcripts)} transcripts")
    print(f"   - {results['summary']['transcripts_by_country']}")
    print(f"   - {results['summary']['transcripts_by_deal_type']}")
    print()
    
    # Analyze Dan's 5 categories
    print("=" * 80)
    print("ANALYZING DAN'S 5 VALIDATED CATEGORIES")
    print("=" * 80)
    
    for category, keywords in DANS_CATEGORIES.items():
        print(f"\n🔍 {category}")
        
        category_results = {
            'total_deals': 0,
            'by_country': defaultdict(int),
            'by_deal_type': defaultdict(int),
            'matches': []
        }
        
        processed_opps = set()  # Track to avoid double-counting
        
        for transcript_row in transcripts:
            transcript = transcript_row.get('TRANSCRIPT_TEXT', '')
            opp_id = transcript_row.get('OPPORTUNITY_ID', '')
            
            if not transcript or opp_id in processed_opps:
                continue
            
            # Check each keyword
            for keyword in keywords:
                if keyword.lower() in transcript.lower():
                    # Validate it's a legitimate gap
                    is_legit, reason = is_legitimate_gap(transcript, keyword)
                    
                    if is_legit:
                        context = extract_context(transcript, keyword, window=150)
                        
                        category_results['matches'].append({
                            'opportunity_id': opp_id,
                            'account_name': transcript_row.get('ACCOUNT_NAME', 'Unknown'),
                            'country': transcript_row.get('COUNTRY', 'Unknown'),
                            'deal_type': transcript_row.get('DEAL_TYPE', 'Unknown'),
                            'keyword': keyword,
                            'context': context,
                            'reason': reason
                        })
                        
                        category_results['by_country'][transcript_row.get('COUNTRY', 'Unknown')] += 1
                        category_results['by_deal_type'][transcript_row.get('DEAL_TYPE', 'Unknown')] += 1
                        processed_opps.add(opp_id)
                        break  # Only count once per opportunity
        
        category_results['total_deals'] = len(processed_opps)
        results['dans_categories'][category] = category_results
        
        print(f"   ✅ Found {category_results['total_deals']} deals mentioning {category}")
        if category_results['total_deals'] > 0:
            print(f"      - By country: {dict(category_results['by_country'])}")
            print(f"      - By type: {dict(category_results['by_deal_type'])}")
    
    # Analyze international-specific gaps
    print("\n" + "=" * 80)
    print("ANALYZING INTERNATIONAL-SPECIFIC GAPS")
    print("=" * 80)
    
    for category, keywords in INTERNATIONAL_KEYWORDS.items():
        print(f"\n🔍 {category}")
        
        category_results = {
            'total_deals': 0,
            'by_country': defaultdict(int),
            'by_deal_type': defaultdict(int),
            'matches': []
        }
        
        processed_opps = set()
        
        for transcript_row in transcripts:
            transcript = transcript_row.get('TRANSCRIPT_TEXT', '')
            opp_id = transcript_row.get('OPPORTUNITY_ID', '')
            
            if not transcript or opp_id in processed_opps:
                continue
            
            for keyword in keywords:
                if keyword.lower() in transcript.lower():
                    is_legit, reason = is_legitimate_gap(transcript, keyword)
                    
                    if is_legit:
                        context = extract_context(transcript, keyword, window=150)
                        
                        category_results['matches'].append({
                            'opportunity_id': opp_id,
                            'account_name': transcript_row.get('ACCOUNT_NAME', 'Unknown'),
                            'country': transcript_row.get('COUNTRY', 'Unknown'),
                            'deal_type': transcript_row.get('DEAL_TYPE', 'Unknown'),
                            'keyword': keyword,
                            'context': context,
                            'reason': reason
                        })
                        
                        category_results['by_country'][transcript_row.get('COUNTRY', 'Unknown')] += 1
                        category_results['by_deal_type'][transcript_row.get('DEAL_TYPE', 'Unknown')] += 1
                        processed_opps.add(opp_id)
                        break
        
        category_results['total_deals'] = len(processed_opps)
        
        # Only include if meets threshold (10+ deals)
        if category_results['total_deals'] >= 10:
            results['international_specific'][category] = category_results
            print(f"   ✅ Found {category_results['total_deals']} deals mentioning {category}")
            print(f"      - By country: {dict(category_results['by_country'])}")
            print(f"      - By type: {dict(category_results['by_deal_type'])}")
        else:
            print(f"   ⚠️  Only {category_results['total_deals']} deals (threshold: 10+) - excluding")
    
    # Extract representative quotes (3-5 per category)
    print("\n" + "=" * 80)
    print("EXTRACTING REPRESENTATIVE QUOTES")
    print("=" * 80)
    
    for category, data in results['dans_categories'].items():
        if data['total_deals'] > 0:
            # Get up to 5 diverse quotes (spread across countries if possible)
            quotes = []
            countries_used = set()
            
            for match in data['matches'][:10]:  # Look at first 10
                country = match['country']
                if len(quotes) < 5 and (country not in countries_used or len(quotes) < 3):
                    quotes.append({
                        'account': match['account_name'],
                        'country': country,
                        'context': match['context'][:300]  # Limit to 300 chars
                    })
                    countries_used.add(country)
            
            results['representative_quotes'][category] = quotes
            print(f"\n📝 {category}: {len(quotes)} quotes extracted")
    
    for category, data in results['international_specific'].items():
        if data['total_deals'] > 0:
            quotes = []
            countries_used = set()
            
            for match in data['matches'][:10]:
                country = match['country']
                if len(quotes) < 5 and (country not in countries_used or len(quotes) < 3):
                    quotes.append({
                        'account': match['account_name'],
                        'country': country,
                        'context': match['context'][:300]
                    })
                    countries_used.add(country)
            
            results['representative_quotes'][category] = quotes
            print(f"📝 {category}: {len(quotes)} quotes extracted")
    
    return results


def generate_report(results: Dict, output_path: str):
    """Generate human-readable report from results."""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# TRANSCRIPT PRODUCT GAP ANALYSIS REPORT\n\n")
        f.write("## Summary\n\n")
        f.write(f"- **Total Transcripts Analyzed**: {results['summary']['total_transcripts']}\n")
        f.write(f"- **By Country**: {dict(results['summary']['transcripts_by_country'])}\n")
        f.write(f"- **By Deal Type**: {dict(results['summary']['transcripts_by_deal_type'])}\n\n")
        
        f.write("## Dan's 5 Validated Categories\n\n")
        for category, data in results['dans_categories'].items():
            f.write(f"### {category}\n\n")
            f.write(f"- **Total Deals**: {data['total_deals']}\n")
            f.write(f"- **By Country**: {dict(data['by_country'])}\n")
            f.write(f"- **By Deal Type**: {dict(data['by_deal_type'])}\n\n")
            
            if category in results['representative_quotes']:
                f.write("**Representative Quotes:**\n\n")
                for i, quote in enumerate(results['representative_quotes'][category], 1):
                    f.write(f"{i}. **{quote['account']} ({quote['country']})**: \"{quote['context']}\"\n\n")
        
        if results['international_specific']:
            f.write("\n## International-Specific Gaps (10+ deals)\n\n")
            for category, data in results['international_specific'].items():
                f.write(f"### {category}\n\n")
                f.write(f"- **Total Deals**: {data['total_deals']}\n")
                f.write(f"- **By Country**: {dict(data['by_country'])}\n")
                f.write(f"- **By Deal Type**: {dict(data['by_deal_type'])}\n\n")
                
                if category in results['representative_quotes']:
                    f.write("**Representative Quotes:**\n\n")
                    for i, quote in enumerate(results['representative_quotes'][category], 1):
                        f.write(f"{i}. **{quote['account']} ({quote['country']})**: \"{quote['context']}\"\n\n")


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Analyze Tables International transcripts for product gaps')
    parser.add_argument('--input', required=True, help='Input CSV file with transcripts')
    parser.add_argument('--output-json', default='analysis_results.json', help='Output JSON file')
    parser.add_argument('--output-report', default='analysis_report.md', help='Output markdown report')
    
    args = parser.parse_args()
    
    print("=" * 80)
    print("TABLES INTERNATIONAL - TRANSCRIPT PRODUCT GAP ANALYSIS")
    print("=" * 80)
    print(f"Input: {args.input}")
    print(f"Output JSON: {args.output_json}")
    print(f"Output Report: {args.output_report}")
    print()
    
    # Run analysis
    results = analyze_transcripts(args.input)
    
    # Save JSON results
    with open(args.output_json, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\n✅ Saved detailed results to {args.output_json}")
    
    # Generate human-readable report
    generate_report(results, args.output_report)
    print(f"✅ Saved report to {args.output_report}")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)

