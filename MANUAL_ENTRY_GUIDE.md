# Manual Data Entry Guide

Some data sources require manual entry due to formatting complexity or access restrictions. This guide explains how to collect and enter this data systematically.

## Why Manual Entry?

1. **CCAR Results**: Published in varying formats (PDFs, tables, press releases)
2. **FR Y-9C**: FFIEC bulk download requires authentication
3. **SEC 10-K**: Technology spending not always explicitly stated
4. **Data Validation**: Manual review ensures accuracy

## CCAR Stress Test Results

### Data Sources
- Federal Reserve Board: https://www.federalreserve.gov/publications/stress-tests.htm
- Annual publications: "Comprehensive Capital Analysis and Review"
- Typically released June/July each year

### What to Collect

For each bank and year, collect:

1. **Quantitative Results**:
   - Tier 1 Common Capital Ratio (actual)
   - Tier 1 Common Capital Ratio under stress scenarios:
     - Baseline scenario
     - Adverse scenario
     - Severely adverse scenario
   - Tier 1 Leverage Ratio
   - Supplementary Leverage Ratio

2. **Qualitative Assessment**:
   - Objection status (Yes/No/Conditional)
   - Type: Quantitative or Qualitative
   - Specific concerns mentioned

3. **Data Quality Assessment**:
   - Data quality issues cited
   - Model limitations noted
   - Required remediation actions

### Step-by-Step Process

1. **Navigate to CCAR Publications**:
   ```
   https://www.federalreserve.gov/publications/stress-tests.htm
   ```

2. **Download Annual Report**:
   - Find "CCAR [YEAR]: Assessment Framework and Results"
   - Download PDF

3. **Locate Summary Tables**:
   - Usually in "Results" section
   - Tables labeled "Stressed Capital Ratios" or similar

4. **Enter Data**:
   ```bash
   # Open the template
   data/ccar_results/ccar_manual_template.csv
   ```

5. **Fill in Values**:
   - Bank Name: Use standardized names (see list below)
   - Year: CCAR assessment year
   - All capital ratios as percentages (e.g., 12.5 not 0.125)
   - Objection: TRUE/FALSE
   - Notes: Any relevant context

### Example Entry

| bank_name | year | tier1_common_actual | tier1_stressed_severe | objection | notes |
|-----------|------|---------------------|----------------------|-----------|-------|
| JPMorgan Chase | 2023 | 13.2 | 10.8 | FALSE | Passed all scenarios |
| Wells Fargo | 2023 | 11.1 | 8.9 | FALSE | - |

## FR Y-9C Financial Data

### Data Sources

**Option 1: FFIEC CDR** (Recommended)
- URL: https://cdr.ffiec.gov/
- Requires: Free registration
- Contains: Complete regulatory filings

**Option 2: Federal Reserve NIC**
- URL: https://www.ffiec.gov/npw/
- Search by: Bank name or RSSD ID
- Download: Individual reports

**Option 3: Bank Annual Reports**
- Cross-reference with 10-K filings
- Verify regulatory capital calculations

### What to Collect

For each bank, quarter, and year:

1. **Balance Sheet Items** ($ millions):
   - Total Assets (BHCK2170)
   - Total Equity (BHCK3210)
   - Total Liabilities (BHCK2948)

2. **Income Statement** ($ millions, quarterly):
   - Net Income (BHCK4340)
   - Net Interest Income (BHCK4074)
   - Noninterest Income (BHCK4079)
   - Noninterest Expense (BHCK4093)

3. **Regulatory Capital**:
   - Tier 1 Capital (BHCK8274)
   - Tier 1 Leverage Ratio (BHCK7204)
   - Total Risk-Weighted Assets (BHCKA223)

4. **Asset Quality**:
   - Nonperforming Loans (BHCK1407)
   - Loan Loss Reserves (BHCK3123)

### Step-by-Step Process

1. **Access FFIEC CDR**:
   ```
   https://cdr.ffiec.gov/public/PWS/DownloadBulkData.aspx
   ```

2. **Select Report Type**:
   - Report: "BHCF - Consolidated Bank Holding Company"
   - Reporting Period: Select quarter (03/31, 06/30, 09/30, 12/31)
   - Year: Select year

3. **Download Data**:
   - Format: CSV or TXT
   - Extract relevant schedule codes

4. **Enter Data**:
   ```bash
   # Open template
   data/financial_data/fry9c_manual_template.csv
   ```

### Schedule Codes Reference

| Item | Schedule Code | Description |
|------|---------------|-------------|
| Total Assets | BHCK2170 | Sum of all assets |
| Total Equity | BHCK3210 | Shareholders' equity |
| Net Income | BHCK4340 | Net income (quarterly) |
| Tier 1 Capital | BHCK8274 | Tier 1 capital |
| NPLs | BHCK1407 | Nonperforming loans |

## SEC 10-K Technology Spending

### Challenge
Technology spending is not required to be disclosed separately, so extraction requires careful reading.

### Where to Look

1. **MD&A Section**:
   - "Management Discussion and Analysis"
   - Look for "Technology," "Digital," "IT Investment"

2. **Operating Expenses Note**:
   - Financial statement footnotes
   - "Other Operating Expenses" breakdown

3. **Strategic Initiatives**:
   - Discussion of digital transformation
   - Technology infrastructure modernization

### Keywords to Search

Use Ctrl+F (or Cmd+F) to search for:
- "technology spending"
- "technology investment"
- "IT expenditure"
- "digital transformation"
- "technology initiatives"
- "information technology"
- "IT infrastructure"

### Common Patterns

1. **Explicit Disclosure**:
   ```
   "Technology spending totaled $X billion in 2023..."
   ```

2. **Percentage of Revenue**:
   ```
   "The company invested X% of revenue in technology..."
   ```
   Calculate: Revenue × Percentage

3. **Year-over-Year Change**:
   ```
   "Technology spending increased X% to $Y billion..."
   ```

4. **Capital vs. Operating**:
   ```
   "Technology capital expenditures were $X million..."
   "Technology operating expenses were $Y million..."
   ```
   Record both separately

### Data Entry Fields

In `sec_10k_data.csv`:

- `tech_spending_millions`: Total technology spending
- `it_capex_millions`: IT capital expenditures (subset of total)
- `digital_transformation_mentions`: Count of relevant mentions
- `cloud_mentions`: Number of cloud computing references
- `ai_ml_mentions`: AI/ML technology mentions
- `total_revenue_millions`: For ratio calculation

### Validation Checks

1. **Reasonableness**:
   - Tech spending typically 7-15% of revenue for large banks
   - Year-over-year changes usually <30%

2. **Consistency**:
   - Compare to previous years
   - Check against industry averages

3. **Cross-Reference**:
   - Verify against earnings calls
   - Check investor presentations

## Bank Name Standardization

Use these standardized names for consistency:

| Full Legal Name | Standardized Name |
|-----------------|-------------------|
| JPMorgan Chase & Co. | JPMorgan Chase |
| Bank of America Corporation | Bank of America |
| Citigroup Inc. | Citigroup |
| Wells Fargo & Company | Wells Fargo |
| The Goldman Sachs Group, Inc. | Goldman Sachs |
| Morgan Stanley | Morgan Stanley |
| U.S. Bancorp | U.S. Bancorp |
| The PNC Financial Services Group | PNC Financial |
| Truist Financial Corporation | Truist Financial |
| Capital One Financial Corporation | Capital One |

## Data Quality Checklist

Before finalizing manual entries:

- [ ] All mandatory fields completed
- [ ] Units consistent (millions, percentages)
- [ ] Bank names standardized
- [ ] Dates in YYYY-MM-DD format
- [ ] Numbers reasonable (no obvious errors)
- [ ] Source documented in notes field
- [ ] Cross-checked against at least one other source
- [ ] Outliers investigated and explained

## Tips for Efficiency

1. **Create Collection Spreadsheet**:
   - One tab per data source
   - Pre-populate bank names and years
   - Use formulas for calculations

2. **Work Systematically**:
   - One data source at a time
   - One year at a time
   - Double-check as you go

3. **Document Sources**:
   - Keep URLs in notes
   - Note page numbers from PDFs
   - Record date accessed

4. **Use Research Assistants**:
   - Train on 1-2 examples
   - Implement quality control checks
   - Have second person verify sample

## Common Issues

### Missing Data
- Note as `NULL` or leave blank
- Document reason in notes
- Flag for follow-up

### Conflicting Data
- Prioritize: Official regulatory filing > Annual report > Press release
- Document discrepancy in notes
- Consider averaging or using most recent

### Format Changes
- CCAR and FR Y-9C formats vary by year
- Map old formats to new structure
- Maintain data dictionary

## Getting Help

If stuck:
1. Check scraper.log for automated attempts
2. Review previous years' filings for similar disclosure
3. Search SEC EDGAR for comparable banks
4. Consult Federal Reserve statistical releases
5. Contact data providers' help desks

## Time Estimates

Approximate time per bank-year:

- **CCAR data**: 10-15 minutes
- **FR Y-9C data**: 15-20 minutes (with FFIEC access)
- **SEC 10-K tech spending**: 20-30 minutes
- **Total per bank-year**: ~1 hour

For 35 banks × 8 years = 280 observations:
- Estimated total time: 280-350 hours
- With 2-3 research assistants: 100-150 hours

## Quality Assurance

Implement these QA steps:

1. **10% Sample Verification**:
   - Independent second review
   - Compare results

2. **Outlier Investigation**:
   - Flag values >2 standard deviations
   - Verify source and re-check

3. **Completeness Check**:
   - Count missing values
   - Target <5% missingness

4. **Consistency Validation**:
   - Cross-check calculated ratios
   - Verify temporal trends

Good luck with your data collection! 📊
