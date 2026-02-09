# Banking Research Data Scraper

A comprehensive Python toolkit for collecting data on digital transformation investments and regulatory performance among U.S. Bank Holding Companies (2015-2024).

## Overview

This scraper collects data from four primary sources:

1. **SEC EDGAR** - Technology spending and digital initiatives from 10-K filings
2. **Federal Reserve CCAR** - Stress test results and regulatory assessments
3. **FR Y-9C Reports** - Consolidated financial statements
4. **FRED** - Macroeconomic control variables

## Research Context

This tool supports research examining the relationship between:
- **Digital Transformation** (technology spending, IT capital, digital capabilities)
- **Regulatory Performance** (CCAR results, capital ratios, supervisory assessments)

### Target Population
- U.S. Bank Holding Companies with assets > $100 billion
- Systemically important financial institutions
- Subject to enhanced Federal Reserve supervision (2015-2024)

## Installation

### 1. Clone or Download

```bash
# Download the scraper files
# (Or extract from the provided archive)
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys (Optional but Recommended)

Create a `.env` file in the project root:

```env
# FRED API Key (get free key at https://research.stlouisfed.org/docs/api/api_key.html)
FRED_API_KEY=your_api_key_here

# SEC User Agent (required for SEC EDGAR - use your actual email)
SEC_USER_AGENT=YourName your.email@university.edu
```

## Quick Start

### Basic Usage

```python
from banking_research_scraper import BankingResearchScraper

# Initialize scraper
scraper = BankingResearchScraper(output_dir='data')

# Run complete data collection
scraper.run_full_pipeline()
```

### Using Individual Scrapers

```python
from scrapers import SECScraper, CCARScraper, FRY9CScraper, FREDScraper

# 1. SEC EDGAR 10-K Filings
sec_scraper = SECScraper(output_dir='data')
sec_data = sec_scraper.scrape_all(years=range(2015, 2025))

# 2. CCAR Stress Test Results
ccar_scraper = CCARScraper(output_dir='data')
ccar_data = ccar_scraper.scrape_all()

# 3. FR Y-9C Financial Data
fry9c_scraper = FRY9CScraper(output_dir='data')
financial_data = fry9c_scraper.scrape_all(years=range(2015, 2025))

# 4. FRED Macroeconomic Data
fred_scraper = FREDScraper(output_dir='data', api_key='your_key')
macro_data = fred_scraper.scrape_all(start_year=2015, end_year=2024)
```

## Output Structure

```
data/
├── sec_filings/
│   └── sec_10k_data.csv              # Technology spending indicators
├── ccar_results/
│   ├── ccar_stress_test_results.csv  # Stress test outcomes
│   └── ccar_manual_template.csv      # Template for manual entry
├── financial_data/
│   ├── fry9c_financial_data.csv      # Consolidated financials
│   └── fry9c_manual_template.csv     # Template for manual entry
├── macro_data/
│   ├── fred_macroeconomic_data.csv   # Daily/monthly macro data
│   └── fred_annual_data.csv          # Annual aggregates
└── processed/
    └── panel_dataset.csv              # Merged panel data (coming soon)
```

## Data Variables

### SEC EDGAR Variables
- `tech_spending_millions` - Total technology expenditures
- `it_capex_millions` - IT capital expenditures
- `digital_transformation_mentions` - Count of digital initiative mentions
- `cloud_mentions` - Cloud computing references
- `ai_ml_mentions` - AI/ML technology mentions
- `total_revenue_millions` - Total revenue
- `total_assets_millions` - Total assets

### CCAR Variables
- `tier1_common_ratio_actual` - Current Tier 1 common capital ratio
- `tier1_ratio_stressed` - Projected ratio under stress
- `objection_status` - Federal Reserve objection (Yes/No)
- `qualitative_objection` - Qualitative assessment failure
- `quantitative_objection` - Quantitative requirements failure

### FR Y-9C Variables
- `total_assets` - Total consolidated assets
- `total_equity` - Total shareholders' equity
- `net_income` - Net income
- `tier1_capital` - Tier 1 capital
- `tier1_leverage_ratio` - Tier 1 leverage ratio
- `nonperforming_loans` - NPL total
- `return_on_assets` - ROA (%)
- `return_on_equity` - ROE (%)
- `efficiency_ratio` - Efficiency ratio

### FRED Variables
- `gdp_growth` - Real GDP growth rate
- `unemployment_rate` - Unemployment rate
- `federal_funds_rate` - Federal funds effective rate
- `vix_index` - CBOE Volatility Index
- `treasury_10y` - 10-Year Treasury yield
- `inflation_cpi` - Consumer Price Index

## Important Notes

### Data Availability Challenges

1. **SEC EDGAR Data**
   - Technology spending is not always explicitly disclosed
   - Requires manual review of 10-K narratives for accuracy
   - Different banks use different accounting treatments

2. **CCAR Results**
   - Published in varying formats across years
   - Some detailed data only in PDF attachments
   - May require manual data entry (templates provided)

3. **FR Y-9C Reports**
   - FFIEC data requires authentication for bulk downloads
   - Alternative: Manual data entry using provided templates
   - Consider using Federal Reserve's NIC website directly

4. **FRED Data**
   - Requires free API key for reliable access
   - Without API key, falls back to CSV downloads (less reliable)

### Compliance & Ethics

- **SEC EDGAR**: Limit requests to 10/second per SEC guidelines
- **Federal Reserve**: Be respectful with request frequency
- **User-Agent**: Always identify your research project
- **Data Usage**: Ensure compliance with institutional IRB requirements

### Data Quality Recommendations

1. **Validate SEC data** by spot-checking against original 10-K filings
2. **Cross-reference CCAR results** with Federal Reserve press releases
3. **Verify financial data** against public earnings reports
4. **Check macroeconomic data** for anomalies or missing values

## Troubleshooting

### Common Issues

**"No FRED API key provided"**
- Get free key at https://research.stlouisfed.org/docs/api/api_key.html
- Add to `.env` file or pass directly to FREDScraper

**"SEC rate limiting error"**
- Scraper automatically respects 10 requests/second limit
- If errors persist, increase `request_delay` in `sec_scraper.py`

**"Missing CCAR data"**
- CCAR formats vary by year; some data may require manual entry
- Use provided templates in `ccar_results/ccar_manual_template.csv`

**"FR Y-9C authentication required"**
- FFIEC bulk data requires registration
- Alternative: Use manual template or Chicago Fed's website

## Manual Data Entry

When automated scraping is incomplete, use the provided templates:

1. **CCAR Template**: `data/ccar_results/ccar_manual_template.csv`
   - Source: Federal Reserve CCAR publications
   - URL: https://www.federalreserve.gov/publications/stress-tests.htm

2. **FR Y-9C Template**: `data/financial_data/fry9c_manual_template.csv`
   - Source: FFIEC Central Data Repository
   - URL: https://cdr.ffiec.gov/

## Advanced Usage

### Custom Bank List

```python
sec_scraper = SECScraper()

# Add custom banks
sec_scraper.BANK_CIKS['Custom Bank'] = '0000123456'

# Or replace entire list
sec_scraper.BANK_CIKS = {
    'Bank 1': 'CIK1',
    'Bank 2': 'CIK2',
}
```

### Specific Time Periods

```python
# Just recent years
sec_data = sec_scraper.scrape_all(years=range(2020, 2025))

# Specific quarters for FR Y-9C
fry9c_data = fry9c_scraper.scrape_all(
    years=[2023, 2024],
    quarters=[3, 12]  # Q1=3, Q2=6, Q3=9, Q4=12
)
```

### Parallel Processing (Advanced)

```python
from concurrent.futures import ThreadPoolExecutor

def scrape_bank(bank_info):
    name, cik = bank_info
    return sec_scraper.scrape_10k(cik, name, 2023)

with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(scrape_bank, banks.items())
```

## Research Design Integration

This scraper supports the following research design:

**Research Questions:**
1. RQ1: Correlation between digital transformation and CCAR performance
2. RQ2: Capital ratios differences by technology investment level
3. RQ3: Moderating effects of bank characteristics

**Variables:**
- **Independent**: Technology spending ratios, IT capex, digital capabilities
- **Dependent**: CCAR results, Tier 1 capital ratios, supervisory assessments
- **Controls**: Bank size, profitability, risk profile, macro conditions

**Methodology**: Panel data regression (2015-2024)

## Citation

If you use this scraper in your research, please cite:

```
Gowdru, S. (2025). Banking Research Data Scraper: A tool for collecting 
digital transformation and regulatory performance data. 
University of the Cumberlands. [Software]
```

## Support

For issues, questions, or contributions:
- Check scraper.log for detailed error messages
- Review SEC EDGAR and FRED API documentation
- Consult Federal Reserve publications for CCAR/FR Y-9C formats

## License

This tool is provided for academic research purposes. Please ensure compliance with:
- Your institution's IRB requirements
- SEC EDGAR usage guidelines
- Federal Reserve data policies
- FRED API terms of service

## Version History

- **v1.0** (2025-01): Initial release
  - SEC EDGAR scraper
  - CCAR results scraper
  - FR Y-9C scraper
  - FRED macroeconomic scraper

## Future Enhancements

Planned features:
- [ ] Automated panel data merging
- [ ] Data quality validation scripts
- [ ] NLP for 10-K digital transformation analysis
- [ ] CCAR PDF parsing improvements
- [ ] Interactive data exploration dashboard
- [ ] Integration with Stata/R for analysis

---

**Good luck with your research!** 📊🏦
