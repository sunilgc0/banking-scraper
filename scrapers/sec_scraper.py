"""
SEC EDGAR Scraper
Extracts technology spending and digital transformation indicators from 10-K filings
"""

import os
import time
import logging
import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime
import re

logger = logging.getLogger(__name__)

class SECScraper:
    """Scraper for SEC EDGAR 10-K filings"""
    
    # Major Bank Holding Companies (CIK codes)
    BANK_CIKS = {
        'JPMorgan Chase': '0000019617',
        'Bank of America': '0000070858',
        'Citigroup': '0000831001',
        'Wells Fargo': '0000072971',
        'Goldman Sachs': '0000886982',
        'Morgan Stanley': '0000895421',
        'U.S. Bancorp': '0000036104',
        'PNC Financial': '0000713676',
        'Truist Financial': '0000092230',
        'Capital One': '0000927628',
        'TD Bank': '0001026214',
        'BNY Mellon': '0001126328',
        'State Street': '0000093751',
        'Charles Schwab': '0000316709',
        'M&T Bank': '0000036270',
        'Fifth Third': '0000035527',
        'KeyCorp': '0000091576',
        'Regions Financial': '0000109380',
        'Citizens Financial': '0000759944',
        'Ally Financial': '0001403256',
    }
    
    def __init__(self, output_dir='data'):
        self.output_dir = output_dir
        self.sec_base_url = 'https://www.sec.gov'
        self.headers = {
            'User-Agent': 'Research Project contact@university.edu',  # Replace with your email
            'Accept-Encoding': 'gzip, deflate',
            'Host': 'www.sec.gov'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        
        # Rate limiting: SEC allows 10 requests per second
        self.request_delay = 0.11  # ~9 requests per second to be safe
        
    def scrape_all(self, years=range(2015, 2025)):
        """Scrape 10-K filings for all banks across specified years"""
        all_data = []
        
        for bank_name, cik in self.BANK_CIKS.items():
            logger.info(f"Processing {bank_name} (CIK: {cik})")
            
            for year in years:
                try:
                    filing_data = self.scrape_10k(cik, bank_name, year)
                    if filing_data:
                        all_data.append(filing_data)
                        logger.info(f"  ✓ {year} data collected")
                    else:
                        logger.warning(f"  ✗ {year} data not found")
                    
                    time.sleep(self.request_delay)
                    
                except Exception as e:
                    logger.error(f"  ✗ Error for {year}: {str(e)}")
                    continue
        
        # Save to CSV
        if all_data:
            df = pd.DataFrame(all_data)
            output_path = f'{self.output_dir}/sec_filings/sec_10k_data.csv'
            df.to_csv(output_path, index=False)
            logger.info(f"Saved {len(all_data)} records to {output_path}")
            return df
        else:
            logger.warning("No SEC data collected")
            return pd.DataFrame()
    
    def scrape_10k(self, cik, bank_name, year):
        """Extract technology spending from a specific 10-K filing"""
        try:
            # Get filing URL
            filing_url = self.get_filing_url(cik, year)
            if not filing_url:
                return None
            
            # Download filing
            response = self.session.get(filing_url)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.content, 'html.parser')
            text = soup.get_text()
            
            # Extract technology spending indicators
            tech_spending = self.extract_tech_spending(text)
            it_capex = self.extract_it_capex(text)
            digital_mentions = self.extract_digital_initiatives(text)
            
            return {
                'bank_name': bank_name,
                'cik': cik,
                'year': year,
                'filing_date': self.extract_filing_date(soup),
                'tech_spending_millions': tech_spending,
                'it_capex_millions': it_capex,
                'digital_transformation_mentions': digital_mentions['count'],
                'cloud_mentions': digital_mentions['cloud'],
                'ai_ml_mentions': digital_mentions['ai_ml'],
                'fintech_mentions': digital_mentions['fintech'],
                'total_revenue_millions': self.extract_total_revenue(text),
                'total_assets_millions': self.extract_total_assets(text),
            }
            
        except Exception as e:
            logger.error(f"Error scraping 10-K for {bank_name} {year}: {str(e)}")
            return None
    
    def get_filing_url(self, cik, year):
        """Get URL for 10-K filing for a specific year"""
        # Use SEC EDGAR API to find 10-K filing
        api_url = f'{self.sec_base_url}/cgi-bin/browse-edgar'
        params = {
            'action': 'getcompany',
            'CIK': cik,
            'type': '10-K',
            'dateb': f'{year}1231',
            'owner': 'exclude',
            'count': 40,
            'output': 'xml'
        }
        
        try:
            response = self.session.get(api_url, params=params)
            response.raise_for_status()
            
            # Parse XML to find filing
            soup = BeautifulSoup(response.content, 'xml')
            filings = soup.find_all('filing')
            
            for filing in filings:
                filing_date = filing.find('filingDate').text
                if str(year) in filing_date:
                    filing_href = filing.find('filingHref').text
                    
                    # Get HTML version of filing
                    doc_response = self.session.get(filing_href)
                    doc_soup = BeautifulSoup(doc_response.content, 'html.parser')
                    
                    # Find the main 10-K document
                    table = doc_soup.find('table', class_='tableFile')
                    if table:
                        for row in table.find_all('tr')[1:]:
                            cells = row.find_all('td')
                            if len(cells) >= 4 and '10-K' in cells[3].text:
                                doc_link = cells[2].find('a')['href']
                                return f'{self.sec_base_url}{doc_link}'
            
            return None
            
        except Exception as e:
            logger.error(f"Error getting filing URL: {str(e)}")
            return None
    
    def extract_tech_spending(self, text):
        """Extract technology/IT spending from 10-K text"""
        # Look for patterns like "technology spending", "IT expenditures", etc.
        patterns = [
            r'technology\s+(?:spending|expenditures?|investments?|expenses?)[:\s]+\$?([\d,]+\.?\d*)\s*(?:million|billion)',
            r'information\s+technology[:\s]+\$?([\d,]+\.?\d*)\s*(?:million|billion)',
            r'IT\s+(?:spending|costs|expenses?)[:\s]+\$?([\d,]+\.?\d*)\s*(?:million|billion)',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                try:
                    value = float(matches[0].replace(',', ''))
                    # Convert billions to millions if needed
                    if 'billion' in text.lower():
                        value *= 1000
                    return value
                except:
                    continue
        
        return None
    
    def extract_it_capex(self, text):
        """Extract IT capital expenditures"""
        patterns = [
            r'IT\s+capital\s+expenditures?[:\s]+\$?([\d,]+\.?\d*)\s*(?:million|billion)',
            r'technology\s+capital[:\s]+\$?([\d,]+\.?\d*)\s*(?:million|billion)',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                try:
                    value = float(matches[0].replace(',', ''))
                    if 'billion' in text.lower():
                        value *= 1000
                    return value
                except:
                    continue
        
        return None
    
    def extract_digital_initiatives(self, text):
        """Count mentions of digital transformation keywords"""
        text_lower = text.lower()
        
        return {
            'count': (text_lower.count('digital transformation') + 
                     text_lower.count('digital innovation') +
                     text_lower.count('digital strategy')),
            'cloud': text_lower.count('cloud computing') + text_lower.count('cloud-based'),
            'ai_ml': (text_lower.count('artificial intelligence') + 
                     text_lower.count('machine learning') +
                     text_lower.count(' ai ') + text_lower.count(' ml ')),
            'fintech': text_lower.count('fintech') + text_lower.count('financial technology'),
        }
    
    def extract_total_revenue(self, text):
        """Extract total revenue/income"""
        patterns = [
            r'total\s+(?:revenue|income)[:\s]+\$?([\d,]+\.?\d*)\s*(?:million|billion)',
            r'net\s+revenue[:\s]+\$?([\d,]+\.?\d*)\s*(?:million|billion)',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                try:
                    value = float(matches[0].replace(',', ''))
                    if 'billion' in text.lower():
                        value *= 1000
                    return value
                except:
                    continue
        
        return None
    
    def extract_total_assets(self, text):
        """Extract total assets"""
        pattern = r'total\s+assets[:\s]+\$?([\d,]+\.?\d*)\s*(?:million|billion|trillion)'
        matches = re.findall(pattern, text, re.IGNORECASE)
        
        if matches:
            try:
                value = float(matches[0].replace(',', ''))
                if 'trillion' in text.lower():
                    value *= 1000000
                elif 'billion' in text.lower():
                    value *= 1000
                return value
            except:
                pass
        
        return None
    
    def extract_filing_date(self, soup):
        """Extract the filing date"""
        try:
            # Look for filing date in standard SEC format
            date_elem = soup.find('div', text=re.compile('Filed as of Date'))
            if date_elem:
                date_text = date_elem.find_next('div').text.strip()
                return datetime.strptime(date_text, '%Y%m%d').strftime('%Y-%m-%d')
        except:
            pass
        
        return None
