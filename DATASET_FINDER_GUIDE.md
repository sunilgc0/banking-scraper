# Dataset Location Guide for Banking Research
## Digital Transformation & Regulatory Performance Study (2015-2024)

This guide provides direct links and instructions for finding all datasets needed for your dissertation research.

---

## 📊 DATASET 1: SEC EDGAR - Technology Spending Data

### What You Need
- Technology spending disclosures from 10-K annual reports
- Bank Holding Companies with assets >$100 billion
- Years: 2015-2024

### Direct Access Methods

#### Method 1: SEC EDGAR Database (Free, Official)
**Website:** https://www.sec.gov/edgar/searchedgar/companysearch.html

**Step-by-Step:**
1. Go to SEC EDGAR Company Search
2. Search for each bank by name (e.g., "JPMorgan Chase")
3. Filter by Filing Type: **10-K** (Annual Reports)
4. Select year range: 2015-2024
5. Download each 10-K filing

**Key Banks to Search (CIK Numbers):**
- JPMorgan Chase: CIK 0000019617
- Bank of America: CIK 0000070858
- Citigroup: CIK 0000831001
- Wells Fargo: CIK 0000072971
- Goldman Sachs: CIK 0000886982
- Morgan Stanley: CIK 0000895421
- U.S. Bancorp: CIK 0000036104
- PNC Financial: CIK 0000713676
- Truist Financial: CIK 0000092230
- Capital One: CIK 0000927628

**Direct Link Template:**
```
https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=[CIK_NUMBER]&type=10-K&dateb=&owner=exclude&count=100
```

**What to Look For in 10-K:**
Search for keywords:
- "technology spending"
- "technology investment"
- "information technology"
- "IT expenditure"
- "digital transformation"
- "technology infrastructure"

Typically found in:
- Management Discussion & Analysis (MD&A) section
- Operating Expenses footnotes
- Strategic Initiatives section

#### Method 2: SEC EDGAR Bulk Downloads
**Website:** https://www.sec.gov/dera/data/financial-statement-data-sets.html

- Download quarterly financial statement datasets
- Contains structured data from all filings
- Requires data processing skills

#### Method 3: Commercial Databases (If Available)
- **Capital IQ** (S&P): Technology spending data
- **Bloomberg Terminal**: EDGAR filings + analytics
- **FactSet**: Financial data with technology breakdowns
- **Compustat**: Historical financial data

**Check if your university provides access to these!**

---

## 📊 DATASET 2: Federal Reserve CCAR - Stress Test Results

### What You Need
- CCAR stress test outcomes (2015-2024)
- Capital ratios under stress scenarios
- Objection status and qualitative assessments

### Direct Access (Free, Official)

#### Main Source: Federal Reserve Board
**Website:** https://www.federalreserve.gov/publications/stress-tests.htm

**Annual CCAR Publications (Download These):**

**2024 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20240626a.htm
- Detailed Tables: https://www.federalreserve.gov/publications/files/2024-dfast-results-20240626.pdf

**2023 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20230628a.htm
- PDF: https://www.federalreserve.gov/publications/files/2023-dfast-results-20230628.pdf

**2022 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20220623a.htm
- PDF: https://www.federalreserve.gov/publications/files/2022-dfast-results-20220623.pdf

**2021 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20210624a.htm

**2020 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20200625a.htm

**2019 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20190627a.htm

**2018 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20180628a.htm

**2017 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20170628a.htm

**2016 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20160629a.htm

**2015 CCAR:**
- Results: https://www.federalreserve.gov/newsevents/pressreleases/bcreg20150305a.htm

**Search for All CCAR Results:**
```
https://www.federalreserve.gov/supervisionreg/srresults.htm
```

#### What Data to Extract

From each year's publication, collect:

**Quantitative Results:**
- Tier 1 Common Capital Ratio (Actual)
- Tier 1 Common Capital Ratio (Stressed - Severely Adverse)
- Tier 1 Leverage Ratio
- Minimum capital ratios projected

**Qualitative Assessment:**
- Objection status (Yes/No)
- Conditional approval
- Specific deficiencies noted

**Data Quality:**
- Data quality issues mentioned
- Model risk concerns
- Required remediation

#### Alternative Sources
- **Chicago Fed CCAR Data:** https://www.chicagofed.org/banking/financial-institution-reports/bhc-data
- **BIS CCAR Database:** https://www.bis.org/statistics/full_data_sets.htm

---

## 📊 DATASET 3: FR Y-9C - Consolidated Financial Statements

### What You Need
- Quarterly consolidated financial data
- Bank Holding Companies
- Years: 2015-2024 (Q1-Q4)

### Direct Access Methods

#### Method 1: FFIEC Central Data Repository (CDR) - Official Source
**Website:** https://cdr.ffiec.gov/public/PWS/DownloadBulkData.aspx

**Step-by-Step:**
1. Go to FFIEC CDR
2. Select Report Type: **BHCF** (Consolidated Bank Holding Company)
3. Select Reporting Period: Choose quarter (03/31, 06/30, 09/30, 12/31)
4. Select Year: 2015-2024
5. Download Format: CSV or SDF
6. Click "Download"

**Free Registration Required:**
- Create account at: https://cdr.ffiec.gov/
- Approval usually within 24 hours

**Note:** You'll need RSSD IDs for specific banks (see list below)

#### Method 2: Federal Reserve National Information Center (NIC)
**Website:** https://www.ffiec.gov/npw/

**Search by Bank:**
1. Enter bank name (e.g., "JPMorgan Chase")
2. View institution details
3. Click "Financial & Structure Data Reports"
4. Download FR Y-9C reports

**Direct Search:** https://www.ffiec.gov/nicpubweb/nicweb/SearchForm.aspx

#### Method 3: Chicago Federal Reserve - Bank Data
**Website:** https://www.chicagofed.org/banking/financial-institution-reports/bhc-data

**Features:**
- Historical BHC data
- Pre-formatted Excel files
- Includes FR Y-9C data
- Free download

**Direct Download:** https://www.chicagofed.org/applications/bhc-data/bhc-data-search

#### Method 4: Individual Bank Websites
Each bank posts their regulatory reports:
- Look for "Investor Relations" → "Regulatory Filings"
- Download FR Y-9C quarterly reports
- Usually in PDF format

### RSSD IDs for Major Banks

| Bank Name | RSSD ID |
|-----------|---------|
| JPMorgan Chase | 1039502 |
| Bank of America | 1073757 |
| Citigroup | 1951350 |
| Wells Fargo | 1120754 |
| Goldman Sachs | 2380443 |
| Morgan Stanley | 2162966 |
| U.S. Bancorp | 1119794 |
| PNC Financial | 1069778 |
| Truist Financial | 1131787 |
| Capital One | 1116607 |

### Key FR Y-9C Schedule Codes

You need these specific items:

**Balance Sheet (Schedule HC):**
- BHCK2170: Total Assets
- BHCK3210: Total Equity Capital
- BHCK2948: Total Liabilities

**Income Statement (Schedule HI):**
- BHCK4340: Net Income
- BHCK4074: Net Interest Income
- BHCK4079: Noninterest Income
- BHCK4093: Noninterest Expense

**Regulatory Capital (Schedule HC-R):**
- BHCK8274: Tier 1 Capital
- BHCK7204: Tier 1 Leverage Ratio
- BHCKA223: Total Risk-Weighted Assets

**Asset Quality:**
- BHCK1407: Nonperforming Loans
- BHCK3123: Allowance for Loan Losses

---

## 📊 DATASET 4: FRED - Macroeconomic Data

### What You Need
- Macroeconomic control variables
- Monthly/quarterly frequency
- Years: 2015-2024

### Direct Access (Free, API Available)

#### Main Website
**FRED:** https://fred.stlouisfed.org/

#### Get Free API Key
**Sign Up:** https://research.stlouisfed.org/docs/api/api_key.html
- Free for academic research
- Required for bulk downloads
- Instant approval

### Specific Series to Download

#### Economic Growth
**GDP Growth Rate:**
- Series ID: **A191RL1Q225SBEA**
- Link: https://fred.stlouisfed.org/series/A191RL1Q225SBEA
- Frequency: Quarterly
- Download: Click "Download" → CSV

#### Labor Market
**Unemployment Rate:**
- Series ID: **UNRATE**
- Link: https://fred.stlouisfed.org/series/UNRATE
- Frequency: Monthly

#### Monetary Policy
**Federal Funds Rate:**
- Series ID: **FEDFUNDS**
- Link: https://fred.stlouisfed.org/series/FEDFUNDS
- Frequency: Monthly

#### Financial Markets
**VIX - Volatility Index:**
- Series ID: **VIXCLS**
- Link: https://fred.stlouisfed.org/series/VIXCLS
- Frequency: Daily

**S&P 500 Index:**
- Series ID: **SP500**
- Link: https://fred.stlouisfed.org/series/SP500
- Frequency: Daily

**10-Year Treasury Rate:**
- Series ID: **DGS10**
- Link: https://fred.stlouisfed.org/series/DGS10
- Frequency: Daily

#### Inflation
**Consumer Price Index:**
- Series ID: **CPIAUCSL**
- Link: https://fred.stlouisfed.org/series/CPIAUCSL
- Frequency: Monthly

#### Real Estate
**Housing Starts:**
- Series ID: **HOUST**
- Link: https://fred.stlouisfed.org/series/HOUST
- Frequency: Monthly

#### Banking Sector
**Total Bank Credit:**
- Series ID: **TOTBKCR**
- Link: https://fred.stlouisfed.org/series/TOTBKCR

**Commercial Paper Rate:**
- Series ID: **CPFF**
- Link: https://fred.stlouisfed.org/series/CPFF

### Bulk Download Method

**Using FRED API:**
```
https://api.stlouisfed.org/fred/series/observations?series_id=GDP&api_key=YOUR_API_KEY&file_type=json
```

**Using FRED Excel Add-in:**
- Download: https://research.stlouisfed.org/fred-addin/
- Pull data directly into Excel

---

## 🎯 ADDITIONAL HELPFUL DATASETS

### Bank-Level Digital Technology Data

**1. IT Spending Benchmarks**
- **Gartner IT Spending:** https://www.gartner.com/en/industries/banking-and-investment-services
- **IDC Financial Insights:** https://www.idc.com/getdoc.jsp?containerId=IDC_P37686
- (May require subscription - check university access)

**2. Digital Banking Rankings**
- **BCG Digital Banking Maturity:** Public reports
- **Forrester Banking Innovation Index:** Annual rankings
- **Celent Model Bank Awards:** https://www.celent.com/

**3. Technology Adoption Indicators**
- **FinTech Partnership Announcements:** Search press releases
- **Cloud Computing Adoption:** From 10-K risk factors
- **AI/ML Mentions:** Text analysis of annual reports

### Regulatory Data

**1. OCC Enforcement Actions**
- **Website:** https://www.occ.gov/topics/supervision-and-examination/enforcement-actions/index-enforcement-actions.html
- Download enforcement action database

**2. FDIC Bank Data**
- **Website:** https://banks.data.fdic.gov/
- Institution Directory
- Financial data and ratios

**3. Federal Reserve Supervisory Ratings**
- Not publicly available for all banks
- May find some in press releases for specific institutions

### Academic/Research Datasets

**1. WRDS (Wharton Research Data Services)**
- Check if your university subscribes
- Contains: Compustat, CRSP, IBES
- Link: https://wrds-www.wharton.upenn.edu/

**2. SNL Financial (S&P Global)**
- Banking industry data
- Technology spending metrics
- May require subscription

**3. BankScope/Orbis Bank Focus (Bureau van Dijk)**
- International bank data
- Financial ratios
- Check university access

---

## 📋 DATA COLLECTION WORKFLOW

### Recommended Order

**Week 1: SEC EDGAR Data**
1. Download all 10-K filings for 35-50 banks (2015-2024)
2. Create spreadsheet for technology spending extraction
3. Read each 10-K, extract tech spending figures
4. Cross-validate with earnings calls/investor presentations

**Week 2: CCAR Data**
1. Download all CCAR publications (2015-2024)
2. Extract stress test results into Excel template
3. Note objections and qualitative assessments
4. Verify against Federal Reserve press releases

**Week 3: FR Y-9C Data**
1. Register for FFIEC CDR access
2. Download quarterly reports for all banks
3. Extract key schedule items
4. Calculate derived ratios (ROA, ROE, etc.)

**Week 4: FRED Data**
1. Get FRED API key
2. Download all macroeconomic series
3. Convert to quarterly/annual frequency
4. Merge with bank data by date

**Week 5: Data Cleaning & Validation**
1. Check for missing values
2. Validate against multiple sources
3. Handle outliers
4. Create final panel dataset

---

## 🛠️ TOOLS & RESOURCES

### Data Collection Tools
- **Excel/Google Sheets:** For manual data entry
- **Python/R:** For automated extraction (your scraper!)
- **Stata/SAS:** For panel data analysis
- **Power Query:** For combining datasets in Excel

### Documentation Tools
- **Zotero/Mendeley:** Track data sources
- **Git/GitHub:** Version control for data
- **README files:** Document data collection decisions

### Validation Resources
- **Cross-check calculations:** Use bank investor presentations
- **Industry reports:** Verify against consulting firm reports
- **News articles:** Confirm major events (mergers, regulatory actions)

---

## ✅ DATA QUALITY CHECKLIST

Before analysis:
- [ ] All 35-50 target banks covered
- [ ] All years 2015-2024 included
- [ ] Missing data <5% for key variables
- [ ] Outliers investigated and documented
- [ ] Data from official regulatory sources
- [ ] Cross-validated against multiple sources
- [ ] Panel structure balanced (or missingness documented)
- [ ] Units consistent (millions, percentages, etc.)
- [ ] Variable names standardized
- [ ] Data dictionary created

---

## 📞 HELP & SUPPORT

### Official Data Sources Support
- **SEC EDGAR:** edgarhelp@sec.gov
- **FFIEC CDR:** CDRHelp@ffiec.gov
- **FRED API:** stlsFRED@stls.frb.org
- **Federal Reserve:** https://www.federalreserve.gov/contactus.htm

### University Resources
- **Library Research Help:** Check for data librarian
- **Research Computing:** Help with data processing
- **Statistical Consulting:** Panel data methodology

### Academic Communities
- **Financial Management Association:** https://www.fma.org/
- **American Finance Association:** https://afajof.org/
- **SSRN:** Search for similar papers and contact authors

---

## 🎓 CITATION & ATTRIBUTION

When using these datasets in your dissertation:

**SEC EDGAR:**
```
U.S. Securities and Exchange Commission. (2024). EDGAR Database. 
https://www.sec.gov/edgar
```

**Federal Reserve CCAR:**
```
Board of Governors of the Federal Reserve System. (2024). 
Comprehensive Capital Analysis and Review. 
https://www.federalreserve.gov/publications/stress-tests.htm
```

**FR Y-9C:**
```
Federal Financial Institutions Examination Council. (2024). 
Central Data Repository. https://cdr.ffiec.gov/
```

**FRED:**
```
Federal Reserve Bank of St. Louis. (2024). Federal Reserve 
Economic Data [Data set]. https://fred.stlouisfed.org/
```

---

## 🚀 READY TO START?

### Quick Start Steps:
1. **Prioritize:** Start with FRED data (easiest, fully automated)
2. **Register:** Get FFIEC CDR account today (takes 24hrs)
3. **Download:** Begin with 2023-2024 CCAR results
4. **Validate:** Test your scraper on 2-3 banks first
5. **Scale:** Expand to full sample once validated

### Estimated Timeline:
- **Automated (FRED):** 1 day
- **Semi-automated (FR Y-9C):** 1-2 weeks
- **Manual (CCAR):** 2-3 weeks
- **Manual (SEC 10-K):** 3-4 weeks
- **Total:** 6-8 weeks for complete dataset

Good luck with your data collection! 📊🎓
