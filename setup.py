#!/usr/bin/env python3
"""
Complete Setup Script
Runs all steps to build the Bangladesh Location System
"""

import subprocess
import sys

def run_script(script_name, description):
    """Run a Python script and handle errors"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run([sys.executable, script_name], check=True)
        print(f"✓ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error running {script_name}: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("🇧🇩 BANGLADESH LOCATION DATA SYSTEM - COMPLETE SETUP")
    print("="*60)
    
    steps = [
        ("scraper.py", "Data Scraping from GitHub"),
        ("city_corps.py", "City Corporation Data Building"),
        ("cleaner.py", "Data Cleaning & Normalization"),
        ("validator.py", "Data Validation"),
        ("unified_exporter.py", "Unified Data Export")
    ]
    
    success_count = 0
    
    for script, description in steps:
        if run_script(script, description):
            success_count += 1
        else:
            print(f"\n⚠️  Setup stopped at: {description}")
            break
    
    print("\n" + "="*60)
    if success_count == len(steps):
        print("✅ SETUP COMPLETED SUCCESSFULLY!")
        print("="*60)
        print("\n📂 Generated Files:")
        print("  - data/raw/bangladesh-raw.json")
        print("  - data/cleaned/bangladesh-cleaned.json")
        print("  - data/city_corps/city-corporations.json")
        print("  - data/validation-report.txt")
        print("  - exports/bangladesh-location-unified.json")
        print("\n🌐 Demo Files:")
        print("  - order-form-complete.html (Complete Order Form)")
        print("  - order-location-demo.html (Location Selector Demo)")
        print("\n🚀 Next Steps:")
        print("  1. Open order-form-complete.html in your browser")
        print("  2. Test the location dropdowns")
        print("  3. Try ordering from different locations")
        print("  4. Integrate the JSON data into your application")
    else:
        print(f"⚠️  SETUP INCOMPLETE ({success_count}/{len(steps)} steps completed)")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
