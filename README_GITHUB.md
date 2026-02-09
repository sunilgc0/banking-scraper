# Banking Research Data Scraper

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Research](https://img.shields.io/badge/Research-Dissertation-green.svg)](https://www.ucumberlands.edu/)

A comprehensive Python toolkit for collecting data on digital transformation investments and regulatory performance among U.S. Bank Holding Companies (2015-2024).

## 🎯 Overview

This scraper automates data collection from four primary sources for banking research:

1. **SEC EDGAR** - Technology spending and digital initiatives from 10-K filings
2. **Federal Reserve CCAR** - Comprehensive Capital Analysis and Review stress test results
3. **FR Y-9C Reports** - Consolidated financial statements for Bank Holding Companies
4. **FRED** - Federal Reserve Economic Data (macroeconomic indicators)

### Research Context

This tool supports empirical research examining the relationship between:
- **Digital Transformation** (technology spending, IT capital, digital capabilities)
- **Regulatory Performance** (CCAR results, capital ratios, supervisory assessments)

**Target Population**: U.S. Bank Holding Companies with assets > $100 billion subject to enhanced Federal Reserve supervision.

## ✨ Features

- ✅ **Automated Data Collection** from 4 major regulatory and financial sources
- ✅ **Rate Limiting** - Respects SEC, Federal Reserve, and FRED API guidelines
- ✅ **Manual Entry Templates** for complex data requiring human verification
- ✅ **Comprehensive Logging** with detailed error tracking
- ✅ **Data Validation** and quality checks
- ✅ **Panel Data Preparation** ready for statistical analysis
- ✅ **35-50 Major BHCs** coverage (JPMorgan Chase, Bank of America, Citigroup, etc.)
- ✅ **Extensive Documentation** with examples and guides

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/[your-username]/banking-research-scraper.git
cd banking-research-scraper

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# Edit .env and add your FRED API key and email
```

### Configuration

Get a free FRED API key at: https://research.stlouisfed.org/docs/api/api_key.html

Edit `.env`:
```env
FRED_API_KEY=your_api_key_here
SEC_USER_AGENT=YourName your.email@institution.edu
```

### Run Setup

```bash
python setup.py
```

This verifies:
- Python version (3.8+)
- All dependencies installed
- Network connectivity
- Directory structure

### Collect Data

**Option 1: Full Pipeline**
```bash
python banking_research_scraper.py
```

**Option 2: Individual Scrapers**
```python
from scrapers import SECScraper, CCARScraper, FREDScraper

# SEC 10-K filings
sec = SECScraper()
sec_data = sec.scrape_all(years=range(2022, 2024))

# CCAR stress tests
ccar = CCARScraper()
ccar_data = ccar.scrape_all()

# Macroeconomic data
fred = FREDScraper(api_key='your_key')
macro_data = fred.scrape_all(start_year=2022, end_year=2023)
```

### Explore Examples

```bash
python examples.py
```

## 📊 Output Data

The scraper creates organized CSV files:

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
│   ├── fred_macroeconomic_data.csv   # Daily/monthly indicators
│   └── fred_annual_data.csv          # Annual aggregates
└── processed/
    └── panel_dataset.csv              # Merged panel data
```

### Key Variables Collected

**Digital Transformation (Independent Variables)**
- Technology spending ($ millions)
- IT capital expenditures
- Digital transformation mentions
- Cloud computing, AI/ML, FinTech mentions

**Regulatory Performance (Dependent Variables)**
- CCAR stress test results
- Tier 1 capital ratios
- Objection status
- Supervisory assessments

**Control Variables**
- Bank size (total assets)
- Profitability (ROA, ROE)
- Risk profile (NPL ratio)
- Macroeconomic indicators (GDP, unemployment, VIX, etc.)

## 📖 Documentation

- **[README.md](README.md)** - Comprehensive documentation
- **[QUICK_START.md](QUICK_START.md)** - 5-minute setup guide
- **[MANUAL_ENTRY_GUIDE.md](MANUAL_ENTRY_GUIDE.md)** - Manual data collection procedures
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - File organization

## 🔧 Project Structure

```
banking-research-scraper/
├── banking_research_scraper.py    # Main orchestrator
├── setup.py                        # Setup & verification
├── examples.py                     # Usage examples
├── requirements.txt                # Dependencies
├── scrapers/                       # Data collection modules
│   ├── sec_scraper.py             # SEC EDGAR
│   ├── ccar_scraper.py            # CCAR results
│   ├── fry9c_scraper.py           # FR Y-9C financials
│   └── fred_scraper.py            # FRED macro data
└── data/                           # Output directory
```

## 🎓 Research Integration

This tool supports the following research design:

**Research Questions**
1. RQ1: Correlation between digital transformation and CCAR performance
2. RQ2: Capital ratio differences by technology investment level
3. RQ3: Moderating effects of bank characteristics

**Methodology**: Panel data regression analysis (2015-2024)

**Theoretical Framework**: Resource-Based View, Dynamic Capabilities Theory, Institutional Theory

## ⚠️ Important Notes

### Data Collection Challenges

1. **SEC EDGAR**: Technology spending not always explicitly disclosed; requires narrative analysis
2. **CCAR Results**: Published in varying formats; may require manual entry (templates provided)
3. **FR Y-9C**: FFIEC requires authentication; manual templates available
4. **Time Required**: Full collection takes 2-4 hours depending on years selected

### Compliance

- **Rate Limits**: Scraper respects SEC (10 req/sec) and API limits
- **User-Agent**: Required for SEC EDGAR (add your email in `.env`)
- **Data Usage**: Ensure compliance with institutional IRB requirements
- **Terms of Service**: Review policies for SEC, Federal Reserve, and FRED

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 Citation

If you use this tool in your research, please cite:

```bibtex
@software{gowdru2025banking,
  author = {Gowdru, Sunil},
  title = {Banking Research Data Scraper: A toolkit for collecting digital 
           transformation and regulatory performance data},
  year = {2025},
  institution = {University of the Cumberlands},
  url = {https://github.com/[your-username]/banking-research-scraper}
}
```

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

This software is developed for academic research purposes. Users must comply with data source terms of service and applicable regulations.

## 🙏 Acknowledgments

- **University of the Cumberlands** - Doctoral program support
- **SEC EDGAR** - Public company filings
- **Federal Reserve** - CCAR results and FR Y-9C data
- **Federal Reserve Bank of St. Louis** - FRED API

## 📧 Contact

**Sunil Gowdru**  
Doctoral Candidate, Information Technology  
University of the Cumberlands

For questions, issues, or suggestions:
- Open an issue on GitHub
- Check the documentation in the `docs/` folder
- Review `scraper.log` for debugging

## 🔮 Future Enhancements

Planned features:
- [ ] Automated panel data merging
- [ ] Advanced NLP for 10-K analysis
- [ ] CCAR PDF parsing improvements
- [ ] Interactive data exploration dashboard
- [ ] Stata/R export formats
- [ ] Additional data sources (FDIC, OCC)

---

**Star ⭐ this repository if you find it useful for your research!**
