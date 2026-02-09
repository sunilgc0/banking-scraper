"""
CCAR Scraper
Extracts Comprehensive Capital Analysis and Review (CCAR) stress test results
from Federal Reserve publications
"""

import os
import time
import logging
import requests
import pandas as pd
from bs4 import BeautifulSoup
import re
from io import BytesIO

logger = logging.getLogger(__name__)

class CCARScraper:
    """Scraper for CCAR stress test results from Federal Reserve"""
    
    # Federal Reserve CCAR result URLs (these are public releases)
    CCAR_URLS = {
        2015: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20150305a.htm',
        2016: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20160629a.htm',
        2017: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20170628a.htm',
        2018: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20180628a.htm',
        2019: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20190627a.htm',
        2020: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20200625a.htm',
        2021: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20210624a.htm',
        2022: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20220623a.htm',
        2023: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20230628a.htm',
        2024: 'https://www.federalreserve.gov/newsevents/pressreleases/bcreg20240626a.htm',
    }
    
    # Bank name standardization
    BANK_MAPPINGS = {
        'JPMorgan Chase & Co.': 'JPMorgan Chase',
        'Bank of America Corporation': 'Bank of America',
        'Citigroup Inc.': 'Citigroup',
        'Wells Fargo & Company': 'Wells Fargo',
        'The Goldman Sachs Group, Inc.': 'Goldman Sachs',
        'Morgan Stanley': 'Morgan Stanley',
        'U.S. Bancorp': 'U.S. Bancorp',
        'The PNC Financial Services Group, Inc.': 'PNC Financial',
        'Truist Financial Corporation': 'Truist Financial',
        'Capital One Financial Corporation': 'Capital One',
        'The Bank of New York Mellon Corporation': 'BNY Mellon',
        'State Street Corporation': 'State Street',
        'The Charles Schwab Corporation': 'Charles Schwab',
    }
    
    def __init__(self, output_dir='data'):
        self.output_dir = output_dir
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Research Project)'
        })
    
    def scrape_all(self, years=None):
        """Scrape CCAR results for all available years"""
        if years is None:
            years = self.CCAR_URLS.keys()
        
        all_results = []
        
        for year in years:
            logger.info(f"Scraping CCAR {year} results...")
            try:
                year_data = self.scrape_year(year)
                if year_data:
                    all_results.extend(year_data)
                    logger.info(f"  ✓ Collected {len(year_data)} bank results for {year}")
                else:
                    logger.warning(f"  ✗ No data found for {year}")
                
                time.sleep(1)  # Be respectful to Federal Reserve servers
                
            except Exception as e:
                logger.error(f"  ✗ Error scraping {year}: {str(e)}")
                continue
        
        # Save to CSV
        if all_results:
            df = pd.DataFrame(all_results)
            output_path = f'{self.output_dir}/ccar_results/ccar_stress_test_results.csv'
            df.to_csv(output_path, index=False)
            logger.info(f"Saved {len(all_results)} CCAR records to {output_path}")
            return df
        else:
            logger.warning("No CCAR data collected")
            return pd.DataFrame()
    
    def scrape_year(self, year):
        """Scrape CCAR results for a specific year"""
        url = self.CCAR_URLS.get(year)
        if not url:
            logger.warning(f"No URL configured for CCAR {year}")
            return None
        
        try:
            # Download the press release
            response = self.session.get(url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Try to find tables with stress test results
            tables = soup.find_all('table')
            
            results = []
            for table in tables:
                # Look for tables containing capital ratios
                table_text = table.get_text().lower()
                if any(keyword in table_text for keyword in 
                      ['tier 1', 'capital ratio', 'minimum', 'severely adverse']):
                    
                    # Parse the table
                    df_table = pd.read_html(str(table))[0]
                    
                    # Process each bank in the table
                    for idx, row in df_table.iterrows():
                        bank_data = self.parse_bank_result(row, year)
                        if bank_data:
                            results.append(bank_data)
            
            # Also try to download PDF attachments with detailed results
            pdf_results = self.scrape_pdf_results(soup, year)
            if pdf_results:
                results.extend(pdf_results)
            
            return results if results else None
            
        except Exception as e:
            logger.error(f"Error scraping CCAR {year}: {str(e)}")
            return None
    
    def parse_bank_result(self, row, year):
        """Parse a single bank's CCAR result from table row"""
        try:
            # This is a simplified parser - actual implementation would need
            # to handle the specific format of each year's results
            
            # Look for bank name in first column
            bank_name = None
            for col in row:
                if isinstance(col, str) and any(bank in col for bank in self.BANK_MAPPINGS.keys()):
                    bank_name = self.standardize_bank_name(col)
                    break
            
            if not bank_name:
                return None
            
            # Extract capital ratios
            # Format varies by year, so this is a template
            result = {
                'bank_name': bank_name,
                'year': year,
                'tier1_common_ratio_actual': self.extract_number(row, 'tier 1'),
                'tier1_ratio_stressed': self.extract_number(row, 'stressed'),
                'leverage_ratio': self.extract_number(row, 'leverage'),
                'objection': self.check_objection(row),
            }
            
            return result
            
        except Exception as e:
            logger.debug(f"Error parsing bank result: {str(e)}")
            return None
    
    def scrape_pdf_results(self, soup, year):
        """Download and parse PDF attachments with detailed results"""
        # Federal Reserve often publishes detailed results in PDF format
        results = []
        
        try:
            # Find PDF links
            pdf_links = soup.find_all('a', href=re.compile(r'\.pdf$', re.I))
            
            for link in pdf_links:
                pdf_url = link['href']
                if not pdf_url.startswith('http'):
                    pdf_url = f'https://www.federalreserve.gov{pdf_url}'
                
                # Download PDF
                logger.debug(f"Downloading PDF: {pdf_url}")
                # Note: PDF parsing would require additional libraries like PyPDF2
                # For now, we'll create placeholder for manual data entry
                
        except Exception as e:
            logger.debug(f"Error scraping PDFs: {str(e)}")
        
        return results
    
    def standardize_bank_name(self, name):
        """Standardize bank names to match across datasets"""
        for full_name, short_name in self.BANK_MAPPINGS.items():
            if full_name.lower() in name.lower():
                return short_name
        return name.strip()
    
    def extract_number(self, row, keyword):
        """Extract numeric value from row containing keyword"""
        try:
            for val in row:
                if isinstance(val, (int, float)):
                    return float(val)
                elif isinstance(val, str) and '%' in val:
                    return float(val.replace('%', '').strip())
        except:
            pass
        return None
    
    def check_objection(self, row):
        """Check if the Federal Reserve objected to the capital plan"""
        row_text = ' '.join([str(x).lower() for x in row])
        
        if 'objection' in row_text or 'conditional' in row_text:
            return True
        elif 'no objection' in row_text or 'passed' in row_text:
            return False
        else:
            return None
    
    def create_manual_template(self):
        """Create CSV template for manual CCAR data entry"""
        # Since CCAR results are published in various formats,
        # create a template for manual data entry
        
        template = pd.DataFrame(columns=[
            'bank_name',
            'year',
            'tier1_common_ratio_actual',
            'tier1_common_ratio_stressed_baseline',
            'tier1_common_ratio_stressed_adverse',
            'tier1_common_ratio_stressed_severely_adverse',
            'tier1_leverage_ratio',
            'supplementary_leverage_ratio',
            'objection_status',
            'qualitative_objection',
            'quantitative_objection',
            'notes'
        ])
        
        template_path = f'{self.output_dir}/ccar_results/ccar_manual_template.csv'
        template.to_csv(template_path, index=False)
        logger.info(f"Created manual data entry template: {template_path}")
        
        return template_path
