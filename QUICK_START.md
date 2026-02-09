# Quick Start Guide

## Get Started in 5 Minutes

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
# Copy the template
cp .env.example .env

# Edit .env and add:
# - FRED_API_KEY (get free at https://research.stlouisfed.org/docs/api/api_key.html)
# - SEC_USER_AGENT (your email address)
```

### 3. Run Setup Verification

```bash
python setup.py
```

This will check:
- ✓ Python version (3.8+)
- ✓ All dependencies installed
- ✓ Network connectivity to data sources
- ✓ Directory structure created

### 4. Collect Data

**Option A: Full Pipeline (All Data Sources)**
```bash
python banking_research_scraper.py
```

**Option B: Individual Sources**
```python
from scrapers import SECScraper, FREDScraper

# SEC 10-K filings
sec = SECScraper()
sec_data = sec.scrape_all(years=range(2022, 2024))

# Macroeconomic data
fred = FREDScraper(api_key='your_key')
macro_data = fred.scrape_all(start_year=2022, end_year=2023)
```

### 5. Explore Examples

```bash
python examples.py
```

Choose from:
1. Basic usage
2. Specific banks only
3. Manual templates
4. Custom metrics
5. FRED indicators
6. Data exploration
7. Panel data prep

## What You'll Get

After running the scraper:

```
data/
├── sec_filings/sec_10k_data.csv              # Technology spending
├── ccar_results/ccar_stress_test_results.csv # Stress test outcomes
├── financial_data/fry9c_financial_data.csv   # Financial statements
└── macro_data/fred_macroeconomic_data.csv    # Macro indicators
```

## Important Notes

⚠️ **Rate Limits**: The scraper respects rate limits automatically
⚠️ **Manual Entry**: Some CCAR and FR Y-9C data may require manual entry (templates provided)
⚠️ **Time Required**: Full collection takes 2-4 hours depending on years selected

## Need Help?

1. Check `scraper.log` for detailed error messages
2. Review `README.md` for comprehensive documentation
3. See `MANUAL_ENTRY_GUIDE.md` for manual data collection
4. Check `PROJECT_STRUCTURE.md` for file organization

## For Your Research

This data supports your dissertation research questions:

**RQ1**: Digital transformation ↔ CCAR performance
**RQ2**: Technology investment ↔ Capital ratios  
**RQ3**: Bank characteristics as moderators

Variables collected:
- **Independent**: Tech spending, IT capex, digital mentions
- **Dependent**: CCAR results, Tier 1 ratios
- **Controls**: Bank size, profitability, macro conditions

Ready for panel data regression (2015-2024)! 📊
