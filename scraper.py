#!/usr/bin/env python3
"""
Bangladesh Location Data Scraper
Fetches data from github.com/nuhil/bangladesh-geocode
"""

import urllib.request
import json
import os

class BangladeshDataScraper:
    def __init__(self):
        self.base_url = "https://raw.githubusercontent.com/nuhil/bangladesh-geocode/master/districts"
        self.data = {
            "divisions": {},
            "districts": {},
            "upazilas": {},
            "unions": {}
        }
        
    def fetch_divisions(self):
        """Fetch all divisions"""
        url = "https://raw.githubusercontent.com/nuhil/bangladesh-geocode/master/divisions/divisions.json"
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                divisions = json.loads(response.read().decode('utf-8'))
            print(f"✓ Fetched {len(divisions)} divisions")
            return divisions
        except Exception as e:
            print(f"✗ Error fetching divisions: {e}")
            return []
    
    def fetch_districts(self):
        """Fetch all districts"""
        url = "https://raw.githubusercontent.com/nuhil/bangladesh-geocode/master/districts/districts.json"
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                districts = json.loads(response.read().decode('utf-8'))
            print(f"✓ Fetched {len(districts)} districts")
            return districts
        except Exception as e:
            print(f"✗ Error fetching districts: {e}")
            return []
    
    def fetch_upazilas(self):
        """Fetch all upazilas"""
        url = "https://raw.githubusercontent.com/nuhil/bangladesh-geocode/master/upazilas/upazilas.json"
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                upazilas = json.loads(response.read().decode('utf-8'))
            print(f"✓ Fetched {len(upazilas)} upazilas")
            return upazilas
        except Exception as e:
            print(f"✗ Error fetching upazilas: {e}")
            return []
    
    def fetch_unions(self):
        """Fetch all unions"""
        url = "https://raw.githubusercontent.com/nuhil/bangladesh-geocode/master/unions/unions.json"
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                unions = json.loads(response.read().decode('utf-8'))
            print(f"✓ Fetched {len(unions)} unions")
            return unions
        except Exception as e:
            print(f"✗ Error fetching unions: {e}")
            return []
    
    def scrape_all(self):
        """Scrape all location data"""
        print("\n🔄 Starting Bangladesh Location Data Scraping...")
        print("=" * 60)
        
        divisions = self.fetch_divisions()
        districts = self.fetch_districts()
        upazilas = self.fetch_upazilas()
        unions = self.fetch_unions()
        
        # Save raw data
        raw_data = {
            "divisions": divisions,
            "districts": districts,
            "upazilas": upazilas,
            "unions": unions
        }
        
        os.makedirs("data/raw", exist_ok=True)
        with open("data/raw/bangladesh-raw.json", "w", encoding="utf-8") as f:
            json.dump(raw_data, f, ensure_ascii=False, indent=2)
        
        print("=" * 60)
        print(f"✓ Raw data saved to data/raw/bangladesh-raw.json")
        print(f"  - Divisions: {len(divisions)}")
        print(f"  - Districts: {len(districts)}")
        print(f"  - Upazilas: {len(upazilas)}")
        print(f"  - Unions: {len(unions)}")
        
        return raw_data

if __name__ == "__main__":
    scraper = BangladeshDataScraper()
    scraper.scrape_all()
