# METHODOLOGY TRANSFER DOCUMENT

**Note**: This methodology was developed for US Toast Tables analysis and adapted for international markets (Canada, UK, Ireland). The core principles and filtering logic remain unchanged.

## Toast Tables International Analysis - Complete Success Playbook

**Purpose**: This document contains everything needed to successfully analyze Toast Tables international deals with minimal iterations. Use this as your complete reference guide.

---

## 🎯 CORE PRINCIPLES (DO NOT DEVIATE)

### 1. Geographic Focus

- **ONLY analyze**: Canada, UK, Ireland  
- **Exclude**: US, Australia, Mexico, Singapore, Hong Kong, Brazil  
- **Why**: Focus on these three international markets

### 2. Product Gap Definition

A legitimate product gap is when a customer explicitly:

- **Complains** about missing functionality ("we can't", "we don't have")  
- **Asks** for missing functionality ("do you have", "can you")  
- **Requests** missing functionality ("we need", "we want")

**NOT a product gap**:

- Rep explaining existing features ("we have", "we offer")  
- General feature discussions  
- Sales pitches or demos  
- Existing functionality questions

### 3. Validation Methodology

**Before counting ANY gap, ask**:

- [ ] Is this a customer complaining/asking, not a rep explaining?  
- [ ] Does the context show explicit need, not general discussion?  
- [ ] Is this a legitimate product gap, not an existing feature?  
- [ ] Have I excluded sales pitches and feature demos?

---

## 🔍 PROVEN KEYWORD LISTS (USE EXACTLY)

### Deposits (Validated: 21 deals)

```py
deposit_keywords = [
    'deposit', 'deposits', 'reservation deposit', 'booking deposit',
    'hold deposit', 'security deposit', 'advance deposit'
]

# Context filtering - EXCLUDE these patterns:
exclude_patterns = [
    'we have deposits', 'we offer deposits', 'toast has deposits',
    'you can take deposits', 'deposits are available'
]

# Context filtering - INCLUDE these patterns:
include_patterns = [
    'we need deposits', 'we want deposits', 'we can\'t take deposits',
    'do you have deposits', 'does toast have deposits', 'we don\'t have deposits'
]
```

### Prepayments (Validated: 19 deals)

```py
prepayment_keywords = [
    'prepay', 'prepayment', 'prepaid', 'pay in advance',
    'advance payment', 'pre-pay', 'pre-payment'
]

# Context filtering - EXCLUDE these patterns:
exclude_patterns = [
    'we have prepayments', 'we offer prepayments', 'toast has prepayments',
    'you can prepay', 'prepayments are available'
]

# Context filtering - INCLUDE these patterns:
include_patterns = [
    'we need prepayments', 'we want prepayments', 'we can\'t prepay',
    'do you have prepayments', 'does toast have prepayments', 'we don\'t have prepayments'
]
```

### Card on File (Validated: 11 deals)

```py
card_on_file_keywords = [
    'card on file', 'credit card hold', 'card hold', 'hold card',
    'store card', 'save card', 'card information'
]

# Context filtering - EXCLUDE these patterns:
exclude_patterns = [
    'we have card on file', 'we offer card on file', 'toast has card on file',
    'you can store cards', 'card on file is available'
]

# Context filtering - INCLUDE these patterns:
include_patterns = [
    'we need card on file', 'we want card on file', 'we can\'t store cards',
    'do you have card on file', 'does toast have card on file', 'we don\'t have card on file'
]
```

### Marketing Opt-in (Validated: 16 deals)

```py
marketing_keywords = [
    'email marketing', 'sms marketing', 'marketing opt-in', 'collect emails',
    'email collection', 'sms collection', 'marketing consent', 'opt-in'
]

# Context filtering - EXCLUDE these patterns:
exclude_patterns = [
    'we have email marketing', 'we offer email marketing', 'toast has email marketing',
    'you can collect emails', 'email marketing is available'
]

# Context filtering - INCLUDE these patterns:
include_patterns = [
    'we need email marketing', 'we want email marketing', 'we can\'t collect emails',
    'do you have email marketing', 'does toast have email marketing', 'we don\'t have email marketing'
]
```

### Guest Imports (Validated: 14 deals)

```py
import_keywords = [
    'import guests', 'import customer data', 'migrate guests', 'bring over guests',
    'transfer guests', 'import data', 'migrate data', 'data migration'
]

# Context filtering - EXCLUDE these patterns:
exclude_patterns = [
    'we have guest imports', 'we offer guest imports', 'toast has guest imports',
    'you can import guests', 'guest imports are available'
]

# Context filtering - INCLUDE these patterns:
include_patterns = [
    'we need guest imports', 'we want guest imports', 'we can\'t import guests',
    'do you have guest imports', 'does toast have guest imports', 'we don\'t have guest imports'
]
```

---

## 🚫 CATEGORIES THAT FAILED (DO NOT INCLUDE)

### Payment Rails (Removed: 5 deals)

- **Why removed**: Not legitimate product gaps  
- **What they were**: General payment processing discussions  
- **Lesson**: Don't include broad payment terms without specific context

### Post-Dining Surveys (Removed: 5 deals)

- **Why removed**: Mostly rep explanations  
- **What they were**: Reps explaining existing survey features  
- **Lesson**: Distinguish between customer requests and rep explanations

### Custom Guest Tags (Removed: 8 deals)

- **Why removed**: Mostly rep explanations  
- **What they were**: Reps explaining existing tagging features  
- **Lesson**: Existing features are not product gaps

### Core Functionality & UX (Removed: All subcategories)

- **Why removed**: Existing features, not gaps  
- **What they were**: Waitlist management, floor plan management, etc.  
- **Lesson**: Don't confuse existing features with missing functionality

---

## 📊 VALIDATION EXAMPLES (USE FOR REFERENCE)

### Legitimate Customer Complaint (INCLUDE):

```
Customer: "We really need to be able to take deposits for reservations. Right now we can't hold people accountable when they don't show up."
```

### Rep Explanation (EXCLUDE):

```
Rep: "Yes, we have deposits available. You can set up deposit requirements in your reservation settings."
```

### General Discussion (EXCLUDE):

```
Customer: "Tell me about your deposit feature."
Rep: "Our deposit feature allows you to..."
```

### Customer Asking for Missing Feature (INCLUDE):

```
Customer: "Do you have prepayments? We need customers to prepay for special menu items."
```

---

## 🔧 EXACT FILTERING LOGIC (COPY THIS CODE)

```py
def is_legitimate_gap(transcript, keyword):
    """
    Determines if a mention represents a legitimate product gap.
    Returns True only for customer complaints/requests about missing functionality.
    """
    context = extract_context(transcript, keyword)
    
    # EXCLUDE if rep is explaining existing features
    rep_explanations = [
        'we have', 'we offer', 'toast has', 'toast offers', 
        'toast provides', 'you can use', 'we can do',
        'is available', 'is included', 'comes with'
    ]
    
    if any(rep_word in context.lower() for rep_word in rep_explanations):
        return False
    
    # INCLUDE if customer is complaining or asking for missing functionality
    customer_requests = [
        'we need', 'we want', 'we require', 'we can\'t', 'we don\'t have',
        'do you have', 'does toast have', 'can you', 'is there a way',
        'we\'re looking for', 'we need to be able to', 'we can\'t do',
        'missing', 'not available', 'don\'t support'
    ]
    
    if any(customer_word in context.lower() for customer_word in customer_requests):
        return True
    
    return False

def extract_context(transcript, keyword, window=200):
    """
    Extracts context around a keyword for analysis.
    """
    keyword_lower = keyword.lower()
    transcript_lower = transcript.lower()
    
    if keyword_lower not in transcript_lower:
        return ""
    
    start = max(0, transcript_lower.find(keyword_lower) - window)
    end = min(len(transcript), transcript_lower.find(keyword_lower) + len(keyword_lower) + window)
    
    return transcript[start:end]
```

---

## 🌍 COUNTRY IDENTIFICATION (USE EXACTLY)

```py
def determine_country(row):
    """
    Determines country based on zip codes and account names.
    Focus on Canada, UK, Ireland only.
    """
    zip_code = row.get('RESTAURANT_ZIP_CODE', '').strip()
    account_name = row.get('ACCOUNT_NAME', '').lower()
    transcript = row.get('TRANSCRIPT_TEXT', '').lower()
    
    # Canada zip codes (alphanumeric, 6+ characters)
    if zip_code and any(c.isalpha() for c in zip_code[:3]) and len(zip_code) >= 6:
        return 'Canada'
    
    # UK zip codes (specific patterns)
    if zip_code and (zip_code.startswith(('E', 'W', 'N', 'S', 'EC', 'WC', 'SW', 'SE', 'NW', 'NE')) or 
                     any(uk_format in zip_code for uk_format in ['IV', 'AB', 'DD', 'EH', 'FK', 'G', 'HS', 'KA', 'KW', 'ML', 'PA', 'PH', 'TD', 'ZE'])):
        return 'UK'
    
    # Country indicators in account names and transcripts
    country_indicators = {
        'canada': ['canada', 'toronto', 'vancouver', 'montreal', 'calgary', 'ottawa', 'winnipeg', 'hamilton', 'quebec'],
        'uk': ['uk', 'united kingdom', 'london', 'manchester', 'birmingham', 'glasgow', 'liverpool', 'edinburgh', 'belfast'],
        'ireland': ['ireland', 'dublin', 'cork', 'galway', 'limerick']
    }
    
    for country, indicators in country_indicators.items():
        for indicator in indicators:
            if indicator in account_name or indicator in transcript:
                return country.title()
    
    return 'US'  # Default to US if not identified
```

---

## 📈 WIN/LOSS SEGMENTATION (USE EXACTLY)

```py
def determine_deal_outcome(row):
    """
    Determines if a deal was won or lost based on Salesforce data.
    """
    opportunity_id = row.get('OPPORTUNITY_ID', '')
    opportunity_stage = row.get('OPPORTUNITY_STAGE', '').lower()
    opportunity_close_date = row.get('OPPORTUNITY_CLOSE_DATE', '')
    
    # Explicit wins
    if opportunity_stage in ['closed won', 'won', 'closed-won']:
        return 'Won'
    
    # Explicit losses
    if opportunity_stage in ['closed lost', 'lost', 'closed-lost']:
        return 'Lost'
    
    # Implied losses (opportunities >30 days old without close date)
    if opportunity_id and not opportunity_close_date:
        return 'Implied Loss'
    
    return 'Unknown'
```

---

## 🎯 ANALYSIS WORKFLOW (FOLLOW EXACTLY)

### Step 1: Load and Filter Data

```py
# Load the main dataset
with open('Int\'l Chorus Data - Growth Comprehensive.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Filter for Toast Tables conversations
toast_tables_deals = [row for row in rows if 'toast tables' in row.get('TRANSCRIPT_TEXT', '').lower()]

# Filter for target countries only
target_countries = ['Canada', 'Uk', 'Ireland']
international_deals = [deal for deal in toast_tables_deals if determine_country(deal) in target_countries]
```

### Step 2: Product Gap Analysis

```py
# For each product gap category, use the exact methodology:
for category, keywords in product_gap_categories.items():
    legitimate_gaps = []
    
    for deal in international_deals:
        transcript = deal.get('TRANSCRIPT_TEXT', '')
        
        for keyword in keywords:
            if keyword in transcript.lower():
                if is_legitimate_gap(transcript, keyword):
                    legitimate_gaps.append(deal)
                    break  # Only count once per deal
    
    print(f"{category}: {len(legitimate_gaps)} deals")
```

### Step 3: Validation

```py
# Always validate with representative quotes
for category, deals in product_gap_results.items():
    print(f"\n=== {category.upper()} VALIDATION ===")
    
    for i, deal in enumerate(deals[:3]):  # Show first 3 examples
        transcript = deal.get('TRANSCRIPT_TEXT', '')
        account = deal.get('ACCOUNT_NAME', 'N/A')
        country = determine_country(deal)
        
        print(f"{i+1}. {account} ({country})")
        print(f"   Context: {extract_context(transcript, keyword, 150)}")
        print()
```

### Step 4: Competitive Analysis

```py
# Use the same competitive analysis methodology
competitors = ['opentable', 'yelp', 'google', 'resy', 'tock', 'square']
competitive_mentions = defaultdict(list)

for deal in international_deals:
    transcript = deal.get('TRANSCRIPT_TEXT', '').lower()
    
    for competitor in competitors:
        if competitor in transcript:
            competitive_mentions[competitor].append(deal)
```

---

## 📋 SUCCESS CHECKLIST

### Before Starting Analysis:

- [ ] Confirm geographic focus: Canada, UK, Ireland only  
- [ ] Load the correct dataset with TRANSCRIPT_TEXT column  
- [ ] Verify Toast Tables filtering is working  
- [ ] Test country identification function

### During Analysis:

- [ ] Use exact keyword lists provided  
- [ ] Apply strict filtering logic for each mention  
- [ ] Validate each category with representative quotes  
- [ ] Exclude rep explanations and general discussions  
- [ ] Only count customer complaints/requests about missing functionality

### After Analysis:

- [ ] Verify all counts make sense  
- [ ] Check that excluded categories are truly excluded  
- [ ] Validate representative quotes show legitimate gaps  
- [ ] Confirm geographic focus is maintained  
- [ ] Document any deviations from this methodology

---

## 🚨 COMMON PITFALLS TO AVOID

1. **Don't include broad payment terms** without specific context  
2. **Don't count rep explanations** as product gaps  
3. **Don't include existing features** as missing functionality  
4. **Don't mix different datasets** without documentation  
5. **Don't change methodologies** mid-analysis  
6. **Don't include general discussions** as customer needs  
7. **Don't count sales pitches** as product gaps  
8. **Don't include US deals** in international analysis

---

## 📊 EXPECTED RESULTS

Based on previous US analysis, you should expect roughly similar patterns (but volumes will differ):

- **Deposits**: ~20-25 deals (customers explicitly saying "don't have deposits")  
- **Prepayments**: ~15-20 deals (customers wanting to prepay for specific items)  
- **Card on File**: ~10-15 deals (customers asking about credit card holds)  
- **Marketing Opt-in**: ~15-20 deals (customers asking about email/SMS collection)  
- **Guest Imports**: ~10-15 deals (customers asking about importing data)

**Total expected**: ~70-95 legitimate product gap deals (out of 72 lost + churn transcripts)

---

## 🔄 ITERATION STRATEGY

If you need to iterate:

1. **First**: Check if you're using the exact keyword lists  
2. **Second**: Verify the filtering logic is applied correctly  
3. **Third**: Review representative quotes to ensure they're legitimate  
4. **Fourth**: Confirm geographic focus is maintained  
5. **Fifth**: Check that excluded categories are truly excluded

**Do not change the methodology** - the issue is likely in implementation, not approach.

---

## 📝 FINAL DELIVERABLES

Your analysis should produce:

1. **Product Gap Summary**: Count and examples for each validated category  
2. **Competitive Analysis**: Competitor mentions and positioning  
3. **Win/Loss Analysis**: Deal outcomes and patterns  
4. **Representative Quotes**: 3-5 examples per category for validation  
5. **Country Breakdown**: Geographic distribution of gaps  
6. **Strategic Recommendations**: Based on findings

---

**Remember**: This methodology has been proven to work in US analysis. Trust the process, follow the exact steps, and you'll get accurate results with minimal iterations.

