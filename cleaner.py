#!/usr/bin/env python3
"""
Bangladesh Location Data Cleaner
Cleans and normalizes the raw data
"""

import json
import os

class BangladeshDataCleaner:
    def __init__(self):
        self.cleaned_data = {
            "divisions": [],
            "districts": [],
            "upazilas": [],
            "unions": []
        }
    
    def extract_data(self, raw_data):
        """Extract actual data from PHPMyAdmin export format"""
        for key in ['divisions', 'districts', 'upazilas', 'unions']:
            items = raw_data[key]
            for item in items:
                if item.get('type') == 'table' and 'data' in item:
                    self.cleaned_data[key] = item['data']
                    break
        return self.cleaned_data
    
    def normalize_names(self, data):
        """Normalize location names"""
        name_mappings = {
            'Chittagong': 'Chattogram',
            'Comilla': 'Cumilla',
            'Jessore': 'Jashore',
            'Bogra': 'Bogura'
        }
        
        for key in data:
            for item in data[key]:
                if 'name' in item:
                    for old, new in name_mappings.items():
                        if item['name'] == old:
                            item['name'] = new
        
        return data
    
    def clean(self):
        """Clean the raw data"""
        print("\n🧹 Starting Data Cleaning...")
        print("=" * 60)
        
        # Load raw data
        with open("data/raw/bangladesh-raw.json", "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        
        # Extract data
        data = self.extract_data(raw_data)
        
        # Normalize names
        data = self.normalize_names(data)
        
        # Save cleaned data
        os.makedirs("data/cleaned", exist_ok=True)
        with open("data/cleaned/bangladesh-cleaned.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print("=" * 60)
        print(f"✓ Cleaned data saved to data/cleaned/bangladesh-cleaned.json")
        print(f"  - Divisions: {len(data['divisions'])}")
        print(f"  - Districts: {len(data['districts'])}")
        print(f"  - Upazilas: {len(data['upazilas'])}")
        print(f"  - Unions: {len(data['unions'])}")
        
        return data

if __name__ == "__main__":
    cleaner = BangladeshDataCleaner()
    cleaner.clean()
