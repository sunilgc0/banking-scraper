#!/usr/bin/env python3
"""
Example Usage Script for Banking Research Data Scraper

This script demonstrates various ways to use the scraper toolkit
for collecting data on digital transformation and regulatory performance.
"""

import os
from datetime import datetime
from scrapers import SECScraper, CCARScraper, FRY9CScraper, FREDScraper

def example_1_basic_usage():
    """Example 1: Basic usage - scrape all data sources"""
    print("="*60)
    print("Example 1: Basic Data Collection")
    print("="*60)
    
    # Initialize scrapers
    output_dir = 'data'
    
    # 1. SEC EDGAR
    print("\n1. Collecting SEC EDGAR data...")
    sec_scraper = SECScraper(output_dir)
    sec_data = sec_scraper.scrape_all(years=range(2022, 2024))  # Start with recent years
    print(f"Collected {len(sec_data)} SEC records")
    
    # 2. CCAR Results
    print("\n2. Collecting CCAR stress test results...")
    ccar_scraper = CCARScraper(output_dir)
    ccar_data = ccar_scraper.scrape_all(years=[2022, 2023])
    print(f"Collected {len(ccar_data)} CCAR records")
    
    # 3. FRED Macro Data
    print("\n3. Collecting FRED macroeconomic data...")
    fred_scraper = FREDScraper(output_dir, api_key=os.getenv('FRED_API_KEY'))
    macro_data = fred_scraper.scrape_all(start_year=2022, end_year=2023)
    print(f"Collected macro data: {macro_data.shape}")


def example_2_specific_banks():
    """Example 2: Scrape specific banks only"""
    print("\n" + "="*60)
    print("Example 2: Specific Banks")
    print("="*60)
    
    sec_scraper = SECScraper('data')
    
    # Focus on top 5 banks
    banks_to_scrape = {
        'JPMorgan Chase': '0000019617',
        'Bank of America': '0000070858',
        'Citigroup': '0000831001',
        'Wells Fargo': '0000072971',
        'Goldman Sachs': '0000886982',
    }
    
    # Replace the full bank list
    sec_scraper.BANK_CIKS = banks_to_scrape
    
    # Scrape just 2023
    data = sec_scraper.scrape_all(years=[2023])
    print(f"\nCollected data for {len(data)} bank-years")
    
    # Display results
    if not data.empty:
        print("\nTechnology Spending Summary:")
        print(data[['bank_name', 'year', 'tech_spending_millions', 
                    'digital_transformation_mentions']].to_string())


def example_3_manual_templates():
    """Example 3: Generate manual data entry templates"""
    print("\n" + "="*60)
    print("Example 3: Generate Manual Entry Templates")
    print("="*60)
    
    # CCAR template
    ccar_scraper = CCARScraper('data')
    ccar_template = ccar_scraper.create_manual_template()
    print(f"\nCCAR template created: {ccar_template}")
    
    # FR Y-9C template
    fry9c_scraper = FRY9CScraper('data')
    fry9c_template = fry9c_scraper.create_manual_template()
    print(f"FR Y-9C template created: {fry9c_template}")
    
    print("\nYou can now manually fill these templates with data from:")
    print("- CCAR: https://www.federalreserve.gov/publications/stress-tests.htm")
    print("- FR Y-9C: https://cdr.ffiec.gov/")


def example_4_custom_metrics():
    """Example 4: Extract custom metrics from SEC filings"""
    print("\n" + "="*60)
    print("Example 4: Custom SEC Metrics Extraction")
    print("="*60)
    
    sec_scraper = SECScraper('data')
    
    # Scrape single bank-year
    bank_data = sec_scraper.scrape_10k(
        cik='0000019617',
        bank_name='JPMorgan Chase',
        year=2023
    )
    
    if bank_data:
        print("\nExtracted metrics for JPMorgan Chase 2023:")
        for key, value in bank_data.items():
            print(f"  {key}: {value}")


def example_5_fred_custom_indicators():
    """Example 5: Custom FRED indicators"""
    print("\n" + "="*60)
    print("Example 5: Custom FRED Macroeconomic Indicators")
    print("="*60)
    
    fred_scraper = FREDScraper('data', api_key=os.getenv('FRED_API_KEY'))
    
    # Add custom indicators
    fred_scraper.INDICATORS.update({
        'bank_credit': 'TOTBKCR',      # Total Bank Credit
        'mortgage_rate': 'MORTGAGE30US', # 30-Year Mortgage Rate
        'dollar_index': 'DTWEXBGS',     # Trade-Weighted Dollar Index
    })
    
    # Scrape
    macro_data = fred_scraper.scrape_all(start_year=2020, end_year=2023)
    
    print(f"\nCollected macro data shape: {macro_data.shape}")
    print("\nAvailable indicators:")
    print(macro_data.columns.tolist())


def example_6_data_exploration():
    """Example 6: Quick data exploration"""
    print("\n" + "="*60)
    print("Example 6: Data Exploration")
    print("="*60)
    
    import pandas as pd
    
    # Load collected data
    try:
        sec_data = pd.read_csv('data/sec_filings/sec_10k_data.csv')
        
        print("\nSEC Data Summary:")
        print(f"Total records: {len(sec_data)}")
        print(f"Years covered: {sec_data['year'].min()} - {sec_data['year'].max()}")
        print(f"Banks: {sec_data['bank_name'].nunique()}")
        
        print("\nTechnology Spending Statistics:")
        print(sec_data['tech_spending_millions'].describe())
        
        print("\nDigital Transformation Mentions by Bank:")
        mentions_by_bank = sec_data.groupby('bank_name')['digital_transformation_mentions'].mean()
        print(mentions_by_bank.sort_values(ascending=False).head(10))
        
    except FileNotFoundError:
        print("No data files found. Run data collection first!")


def example_7_panel_data_prep():
    """Example 7: Prepare panel data for analysis"""
    print("\n" + "="*60)
    print("Example 7: Panel Data Preparation")
    print("="*60)
    
    import pandas as pd
    
    try:
        # Load all datasets
        sec_data = pd.read_csv('data/sec_filings/sec_10k_data.csv')
        macro_data = pd.read_csv('data/macro_data/fred_annual_data.csv')
        
        # Merge SEC and macro data
        panel_data = sec_data.merge(
            macro_data,
            on='year',
            how='left'
        )
        
        # Calculate technology intensity ratio
        panel_data['tech_intensity_ratio'] = (
            panel_data['tech_spending_millions'] / 
            panel_data['total_revenue_millions'] * 100
        )
        
        # Sort by bank and year
        panel_data = panel_data.sort_values(['bank_name', 'year'])
        
        # Save
        output_path = 'data/processed/panel_dataset.csv'
        os.makedirs('data/processed', exist_ok=True)
        panel_data.to_csv(output_path, index=False)
        
        print(f"\nPanel dataset created: {output_path}")
        print(f"Shape: {panel_data.shape}")
        print(f"\nColumns: {panel_data.columns.tolist()}")
        
        # Summary statistics
        print("\nTechnology Intensity Summary:")
        print(panel_data.groupby('year')['tech_intensity_ratio'].describe())
        
    except FileNotFoundError as e:
        print(f"Required data file not found: {e}")


def main():
    """Run all examples"""
    print("\n" + "="*70)
    print(" Banking Research Data Scraper - Example Usage")
    print("="*70)
    
    examples = [
        ("Basic Usage", example_1_basic_usage),
        ("Specific Banks", example_2_specific_banks),
        ("Manual Templates", example_3_manual_templates),
        ("Custom SEC Metrics", example_4_custom_metrics),
        ("Custom FRED Indicators", example_5_fred_custom_indicators),
        ("Data Exploration", example_6_data_exploration),
        ("Panel Data Prep", example_7_panel_data_prep),
    ]
    
    print("\nAvailable examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"{i}. {name}")
    
    print("\nEnter example number to run (or 'all' to run all):")
    choice = input("> ").strip().lower()
    
    if choice == 'all':
        for name, func in examples:
            try:
                func()
            except Exception as e:
                print(f"Error in {name}: {str(e)}")
    else:
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(examples):
                examples[idx][1]()
            else:
                print("Invalid choice!")
        except ValueError:
            print("Invalid input!")


if __name__ == "__main__":
    main()
