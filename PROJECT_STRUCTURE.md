# Banking Research Data Scraper - Project Structure

```
banking_research_scraper/
│
├── banking_research_scraper.py    # Main orchestrator script
├── setup.py                        # Setup and verification script
├── examples.py                     # Example usage scripts
├── requirements.txt                # Python dependencies
├── README.md                       # Main documentation
├── MANUAL_ENTRY_GUIDE.md          # Manual data collection guide
├── .env.example                    # Configuration template
│
├── scrapers/                       # Data collection modules
│   ├── __init__.py
│   ├── sec_scraper.py             # SEC EDGAR 10-K filings
│   ├── ccar_scraper.py            # CCAR stress test results
│   ├── fry9c_scraper.py           # FR Y-9C financial data
│   └── fred_scraper.py            # FRED macroeconomic data
│
└── data/                           # Output directory (created by scraper)
    ├── sec_filings/
    │   └── sec_10k_data.csv
    ├── ccar_results/
    │   ├── ccar_stress_test_results.csv
    │   └── ccar_manual_template.csv
    ├── financial_data/
    │   ├── fry9c_financial_data.csv
    │   └── fry9c_manual_template.csv
    ├── macro_data/
    │   ├── fred_macroeconomic_data.csv
    │   └── fred_annual_data.csv
    └── processed/
        └── panel_dataset.csv
```

## File Descriptions

### Main Scripts

**banking_research_scraper.py**
- Main entry point for running complete data collection
- Orchestrates all four scrapers
- Handles logging and error management
- Creates output directory structure

**setup.py**
- Installation and verification script
- Checks Python version and dependencies
- Tests network connectivity
- Creates necessary directories
- Validates configuration

**examples.py**
- Demonstrates various usage patterns
- 7 different example scenarios
- Interactive menu for selecting examples
- Includes data exploration examples

### Configuration

**.env.example**
- Template for environment variables
- API keys (FRED, etc.)
- User agent configuration
- Optional proxy settings
- Copy to `.env` and customize

**requirements.txt**
- All Python package dependencies
- Core: requests, pandas, beautifulsoup4
- Optional: selenium, playwright for advanced scraping
- Data processing: numpy, scipy, statsmodels

### Documentation

**README.md**
- Comprehensive project documentation
- Installation instructions
- Usage examples
- Variable descriptions
- Troubleshooting guide
- Research design integration

**MANUAL_ENTRY_GUIDE.md**
- Guide for manual data collection
- Step-by-step instructions for each data source
- Data quality checklist
- Validation procedures
- Time estimates

### Scraper Modules

**scrapers/__init__.py**
- Package initialization
- Exports all scraper classes

**scrapers/sec_scraper.py**
- SEC EDGAR 10-K filing scraper
- Extracts technology spending
- Captures digital transformation mentions
- Parses financial metrics
- Features:
  - CIK-based bank identification
  - Regex pattern matching for spending
  - Keyword counting for digital initiatives
  - Rate limiting (10 req/sec)

**scrapers/ccar_scraper.py**
- Federal Reserve CCAR results scraper
- Parses stress test outcomes
- Extracts capital ratios
- Identifies objections
- Features:
  - Multi-year result parsing
  - PDF attachment handling
  - Manual template generation
  - Bank name standardization

**scrapers/fry9c_scraper.py**
- FR Y-9C consolidated financials scraper
- FFIEC data repository access
- Schedule code mapping
- Financial ratio calculation
- Features:
  - RSSD ID-based retrieval
  - Quarterly data collection
  - Automatic metric calculation
  - Manual template support

**scrapers/fred_scraper.py**
- FRED macroeconomic data scraper
- API-based data retrieval
- Multiple economic indicators
- Time series aggregation
- Features:
  - 9 key macro indicators
  - Daily to annual resampling
  - CSV fallback without API key
  - Calculated derivative indicators

## Data Output Files

### sec_filings/sec_10k_data.csv
Columns:
- bank_name, cik, year, filing_date
- tech_spending_millions
- it_capex_millions
- digital_transformation_mentions
- cloud_mentions, ai_ml_mentions, fintech_mentions
- total_revenue_millions, total_assets_millions

### ccar_results/ccar_stress_test_results.csv
Columns:
- bank_name, year
- tier1_common_ratio_actual
- tier1_common_ratio_stressed_baseline
- tier1_common_ratio_stressed_adverse
- tier1_common_ratio_stressed_severely_adverse
- objection_status, qualitative_objection, quantitative_objection

### financial_data/fry9c_financial_data.csv
Columns:
- bank_name, rssd_id, year, quarter, report_date
- total_assets, total_equity, total_liabilities
- net_income, net_interest_income, noninterest_income
- tier1_capital, tier1_leverage_ratio, total_risk_weighted_assets
- nonperforming_loans, loan_loss_reserves
- return_on_assets, return_on_equity, tier1_capital_ratio
- efficiency_ratio, npl_ratio

### macro_data/fred_macroeconomic_data.csv
Columns:
- date (index)
- gdp_growth, unemployment_rate, federal_funds_rate
- vix_index, sp500, treasury_10y
- inflation_cpi, housing_starts, commercial_paper

### processed/panel_dataset.csv
Merged panel data combining all sources:
- Bank-year observations
- All variables from above sources
- Calculated ratios and derived metrics
- Ready for statistical analysis

## Usage Workflow

1. **Setup**:
   ```bash
   python setup.py
   ```

2. **Configure**:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Collect Data**:
   ```bash
   python banking_research_scraper.py
   ```

4. **Or Use Individual Scrapers**:
   ```python
   from scrapers import SECScraper
   sec = SECScraper()
   data = sec.scrape_all()
   ```

5. **Manual Entry** (if needed):
   - Use templates in ccar_results/ and financial_data/
   - Follow MANUAL_ENTRY_GUIDE.md

6. **Explore**:
   ```bash
   python examples.py
   ```

## Key Features

✓ Automated data collection from 4 major sources
✓ Rate limiting and respectful scraping
✓ Comprehensive error handling and logging
✓ Manual entry templates for complex data
✓ Data validation and quality checks
✓ Panel data preparation for analysis
✓ Extensive documentation and examples
✓ Modular design for easy customization

## Research Integration

This tool directly supports:

**Research Questions:**
1. Digital transformation ↔ CCAR performance correlation
2. Technology investment ↔ Capital adequacy relationship
3. Bank characteristics as moderators

**Methodology:**
- Panel data regression (2015-2024)
- Fixed effects models
- Control for bank characteristics and macro conditions

**Variables Collected:**
- Independent: Tech spending, IT capex, digital capabilities
- Dependent: CCAR results, capital ratios, supervisory assessments
- Controls: Size, profitability, risk, economic conditions

## Next Steps

After data collection:
1. Data cleaning and validation
2. Merge datasets into panel format
3. Descriptive statistics
4. Panel regression analysis
5. Robustness checks

See README.md for detailed usage instructions.
