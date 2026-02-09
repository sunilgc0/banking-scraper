#!/usr/bin/env python3
"""
Setup and Verification Script for Banking Research Data Scraper

This script:
1. Checks Python version
2. Installs required packages
3. Verifies API connectivity
4. Creates necessary directories
5. Runs basic tests
"""

import sys
import os
import subprocess
import importlib

def check_python_version():
    """Ensure Python 3.8 or higher"""
    print("Checking Python version...")
    version = sys.version_info
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required. You have {version.major}.{version.minor}")
        return False
    
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    return True


def install_dependencies():
    """Install required packages"""
    print("\nInstalling dependencies...")
    
    try:
        subprocess.check_call([
            sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'
        ])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False


def check_dependencies():
    """Verify all required packages are installed"""
    print("\nVerifying installed packages...")
    
    required = [
        'requests',
        'beautifulsoup4',
        'pandas',
        'numpy',
        'lxml',
    ]
    
    missing = []
    for package in required:
        try:
            importlib.import_module(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing.append(package)
    
    if missing:
        print(f"\nMissing packages: {', '.join(missing)}")
        return False
    
    return True


def create_directories():
    """Create necessary output directories"""
    print("\nCreating directory structure...")
    
    directories = [
        'data',
        'data/sec_filings',
        'data/ccar_results',
        'data/financial_data',
        'data/macro_data',
        'data/processed',
        'logs',
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ {directory}/")
    
    return True


def check_env_file():
    """Check if .env file exists"""
    print("\nChecking configuration...")
    
    if os.path.exists('.env'):
        print("✓ .env file found")
        
        # Load and display (without sensitive values)
        try:
            from dotenv import load_dotenv
            load_dotenv()
            
            if os.getenv('FRED_API_KEY'):
                print("  ✓ FRED API key configured")
            else:
                print("  ⚠ FRED API key not set (optional)")
            
            if os.getenv('SEC_USER_AGENT'):
                print("  ✓ SEC User Agent configured")
            else:
                print("  ⚠ SEC User Agent not set")
        except ImportError:
            print("  ⚠ python-dotenv not installed (optional)")
    else:
        print("⚠ .env file not found")
        print("  Copy .env.example to .env and configure your settings")
    
    return True


def test_network_connectivity():
    """Test connectivity to data sources"""
    print("\nTesting network connectivity...")
    
    import requests
    
    sources = [
        ('SEC EDGAR', 'https://www.sec.gov'),
        ('Federal Reserve', 'https://www.federalreserve.gov'),
        ('FRED API', 'https://api.stlouisfed.org'),
    ]
    
    for name, url in sources:
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                print(f"✓ {name} accessible")
            else:
                print(f"⚠ {name} returned status {response.status_code}")
        except requests.RequestException as e:
            print(f"❌ {name} unreachable: {str(e)}")
    
    return True


def run_basic_test():
    """Run a basic scraper test"""
    print("\nRunning basic scraper test...")
    
    try:
        from scrapers import FREDScraper
        
        # Test FRED scraper with a single series
        print("Testing FRED scraper...")
        fred = FREDScraper(output_dir='data/test')
        
        # Try to get GDP data for one year
        test_data = fred.scrape_series('GDP', '2023-01-01', '2023-12-31')
        
        if test_data is not None and not test_data.empty:
            print("✓ FRED scraper working")
            print(f"  Sample data points: {len(test_data)}")
        else:
            print("⚠ FRED scraper returned no data (may need API key)")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        return False


def display_next_steps():
    """Show what to do next"""
    print("\n" + "="*70)
    print(" Setup Complete! Next Steps:")
    print("="*70)
    
    print("""
1. Configure API keys (if not already done):
   - Copy .env.example to .env
   - Get FRED API key: https://research.stlouisfed.org/docs/api/api_key.html
   - Add your email for SEC EDGAR access

2. Run the example script to familiarize yourself:
   python examples.py

3. Start data collection:
   python banking_research_scraper.py

4. For specific use cases, see README.md

5. Monitor progress in scraper.log

Need help? Check the README.md for detailed documentation.
""")


def main():
    """Run setup process"""
    print("="*70)
    print(" Banking Research Data Scraper - Setup & Verification")
    print("="*70)
    
    steps = [
        ("Python Version", check_python_version),
        ("Install Dependencies", install_dependencies),
        ("Verify Packages", check_dependencies),
        ("Create Directories", create_directories),
        ("Check Configuration", check_env_file),
        ("Test Network", test_network_connectivity),
        ("Basic Test", run_basic_test),
    ]
    
    results = []
    for name, func in steps:
        try:
            success = func()
            results.append((name, success))
        except Exception as e:
            print(f"❌ Error in {name}: {str(e)}")
            results.append((name, False))
    
    # Summary
    print("\n" + "="*70)
    print(" Setup Summary")
    print("="*70)
    
    for name, success in results:
        status = "✓" if success else "❌"
        print(f"{status} {name}")
    
    all_passed = all(success for _, success in results)
    
    if all_passed:
        print("\n✓ All checks passed!")
        display_next_steps()
    else:
        print("\n⚠ Some checks failed. Please review errors above.")
        print("You may need to:")
        print("- Install missing dependencies manually")
        print("- Configure network/proxy settings")
        print("- Check your internet connection")


if __name__ == "__main__":
    main()
