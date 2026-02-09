"""
FRED Scraper
Extracts macroeconomic control variables from Federal Reserve Economic Data (FRED)
"""

import os
import logging
import requests
import pandas as pd
from datetime import datetime
import json

logger = logging.getLogger(__name__)

class FREDScraper:
    """Scraper for FRED macroeconomic data"""
    
    # FRED API endpoint
    FRED_API_URL = 'https://api.stlouisfed.org/fred/series/observations'
    
    # Macroeconomic indicators needed for the study
    INDICATORS = {
        'gdp_growth': 'A191RL1Q225SBEA',  # Real GDP Growth Rate
        'unemployment_rate': 'UNRATE',     # Unemployment Rate
        'federal_funds_rate': 'FEDFUNDS',  # Federal Funds Rate
        'vix_index': 'VIXCLS',             # CBOE Volatility Index
        'sp500': 'SP500',                   # S&P 500 Index
        'treasury_10y': 'DGS10',           # 10-Year Treasury Rate
        'inflation_cpi': 'CPIAUCSL',       # Consumer Price Index
        'housing_starts': 'HOUST',         # Housing Starts
        'commercial_paper': 'CPFF',        # Commercial Paper Rates
    }
    
    def __init__(self, output_dir='data', api_key=None):
        self.output_dir = output_dir
        self.api_key = api_key  # FRED API key (free from research.stlouisfed.org)
        
        if not self.api_key:
            logger.warning(
                "No FRED API key provided. "
                "Get a free key at https://research.stlouisfed.org/docs/api/api_key.html"
            )
    
    def scrape_all(self, start_year=2015, end_year=2024):
        """Scrape all macroeconomic indicators"""
        start_date = f"{start_year}-01-01"
        end_date = f"{end_year}-12-31"
        
        all_data = {}
        
        for indicator_name, series_id in self.INDICATORS.items():
            logger.info(f"Downloading {indicator_name} ({series_id})...")
            
            try:
                data = self.scrape_series(series_id, start_date, end_date)
                
                if data is not None and not data.empty:
                    all_data[indicator_name] = data
                    logger.info(f"  ✓ Downloaded {len(data)} observations")
                else:
                    logger.warning(f"  ✗ No data retrieved")
                
            except Exception as e:
                logger.error(f"  ✗ Error downloading {indicator_name}: {str(e)}")
                continue
        
        # Merge all indicators into single DataFrame
        if all_data:
            merged_data = self.merge_indicators(all_data)
            
            # Save to CSV
            output_path = f'{self.output_dir}/macro_data/fred_macroeconomic_data.csv'
            merged_data.to_csv(output_path)
            logger.info(f"Saved macroeconomic data to {output_path}")
            
            # Also create annual aggregates
            annual_data = self.create_annual_aggregates(merged_data)
            annual_path = f'{self.output_dir}/macro_data/fred_annual_data.csv'
            annual_data.to_csv(annual_path)
            logger.info(f"Saved annual aggregates to {annual_path}")
            
            return merged_data
        else:
            logger.warning("No FRED data collected")
            return pd.DataFrame()
    
    def scrape_series(self, series_id, start_date, end_date):
        """Download a single FRED series"""
        try:
            if self.api_key:
                # Use FRED API
                params = {
                    'series_id': series_id,
                    'api_key': self.api_key,
                    'file_type': 'json',
                    'observation_start': start_date,
                    'observation_end': end_date,
                }
                
                response = requests.get(self.FRED_API_URL, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                if 'observations' in data:
                    observations = data['observations']
                    df = pd.DataFrame(observations)
                    df['date'] = pd.to_datetime(df['date'])
                    df['value'] = pd.to_numeric(df['value'], errors='coerce')
                    df = df[['date', 'value']].set_index('date')
                    df.columns = [series_id]
                    
                    return df
                else:
                    logger.warning(f"No observations found for {series_id}")
                    return None
            else:
                # Fallback: download CSV from FRED website
                csv_url = f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}'
                df = pd.read_csv(csv_url, index_col=0, parse_dates=True)
                
                # Filter date range
                df = df[start_date:end_date]
                
                return df
                
        except Exception as e:
            logger.error(f"Error downloading series {series_id}: {str(e)}")
            return None
    
    def merge_indicators(self, data_dict):
        """Merge all indicators into single DataFrame"""
        # Start with first indicator
        merged = None
        
        for indicator_name, df in data_dict.items():
            if merged is None:
                merged = df.copy()
                merged.columns = [indicator_name]
            else:
                # Merge on date index
                df_renamed = df.copy()
                df_renamed.columns = [indicator_name]
                merged = merged.join(df_renamed, how='outer')
        
        # Forward fill missing values (common in quarterly data)
        merged = merged.fillna(method='ffill')
        
        return merged
    
    def create_annual_aggregates(self, daily_data):
        """Create annual aggregates from daily/monthly data"""
        # Resample to annual frequency
        annual = pd.DataFrame()
        
        for col in daily_data.columns:
            if 'rate' in col.lower() or 'index' in col.lower():
                # Use mean for rates and indices
                annual[col] = daily_data[col].resample('Y').mean()
            elif 'growth' in col.lower():
                # Use last value for growth rates
                annual[col] = daily_data[col].resample('Y').last()
            else:
                # Default to mean
                annual[col] = daily_data[col].resample('Y').mean()
        
        # Add year column
        annual['year'] = annual.index.year
        annual = annual.reset_index(drop=True)
        
        # Reorder columns
        cols = ['year'] + [col for col in annual.columns if col != 'year']
        annual = annual[cols]
        
        return annual
    
    def create_quarterly_aggregates(self, daily_data):
        """Create quarterly aggregates from daily/monthly data"""
        quarterly = pd.DataFrame()
        
        for col in daily_data.columns:
            if 'rate' in col.lower() or 'index' in col.lower():
                quarterly[col] = daily_data[col].resample('Q').mean()
            elif 'growth' in col.lower():
                quarterly[col] = daily_data[col].resample('Q').last()
            else:
                quarterly[col] = daily_data[col].resample('Q').mean()
        
        # Add year and quarter columns
        quarterly['year'] = quarterly.index.year
        quarterly['quarter'] = quarterly.index.quarter
        quarterly = quarterly.reset_index(drop=True)
        
        # Reorder columns
        cols = ['year', 'quarter'] + [col for col in quarterly.columns 
                                       if col not in ['year', 'quarter']]
        quarterly = quarterly[cols]
        
        return quarterly
    
    def calculate_additional_indicators(self, data):
        """Calculate additional macroeconomic indicators"""
        result = data.copy()
        
        # GDP growth rate (year-over-year)
        if 'gdp_growth' in result.columns:
            # Already have growth rate
            pass
        
        # Inflation rate (year-over-year CPI change)
        if 'inflation_cpi' in result.columns:
            result['inflation_rate'] = result['inflation_cpi'].pct_change(12) * 100
        
        # Yield curve spread (10Y - Fed Funds)
        if 'treasury_10y' in result.columns and 'federal_funds_rate' in result.columns:
            result['yield_curve_spread'] = (
                result['treasury_10y'] - result['federal_funds_rate']
            )
        
        # Market volatility indicator
        if 'vix_index' in result.columns:
            result['high_volatility'] = (result['vix_index'] > 20).astype(int)
        
        return result
