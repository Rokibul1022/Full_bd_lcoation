#!/usr/bin/env python3
"""
Unified Bangladesh Location Exporter
Combines regular locations with city corporations
"""

import json
import os

class UnifiedExporter:
    def __init__(self):
        self.regular_data = None
        self.city_data = None
    
    def load_data(self):
        """Load all data"""
        with open("data/cleaned/bangladesh-cleaned.json", "r", encoding="utf-8") as f:
            self.regular_data = json.load(f)
        
        with open("data/city_corps/city-corporations.json", "r", encoding="utf-8") as f:
            self.city_data = json.load(f)
    
    def export_unified_optimized(self):
        """Export unified optimized JSON for order management system"""
        unified = {
            "divisions": {},
            "districts": {},
            "city_corporations": {},
            "upazilas": {},
            "thanas": {},
            "unions": {}
        }
        
        # Build divisions
        for division in self.regular_data['divisions']:
            div_id = division['id']
            unified['divisions'][div_id] = {
                "name": division['name'],
                "bn_name": division['bn_name'],
                "districtIds": []
            }
        
        # Build districts with city corporation flag
        city_corp_districts = {cc['district_id'] for cc in self.city_data['city_corporations']}
        
        for district in self.regular_data['districts']:
            dist_id = district['id']
            div_id = district['division_id']
            
            has_city_corp = dist_id in city_corp_districts
            
            unified['districts'][dist_id] = {
                "name": district['name'],
                "bn_name": district['bn_name'],
                "divisionId": div_id,
                "hasCityCorporation": has_city_corp,
                "upazilaIds": [],
                "cityCorporationIds": []
            }
            
            if div_id in unified['divisions']:
                unified['divisions'][div_id]['districtIds'].append(dist_id)
        
        # Build city corporations
        for city_corp in self.city_data['city_corporations']:
            cc_id = city_corp['id']
            dist_id = city_corp['district_id']
            
            unified['city_corporations'][cc_id] = {
                "name": city_corp['name'],
                "bn_name": city_corp['bn_name'],
                "districtId": dist_id,
                "thanaIds": []
            }
            
            if dist_id in unified['districts']:
                unified['districts'][dist_id]['cityCorporationIds'].append(cc_id)
        
        # Build thanas
        for thana in self.city_data['thanas']:
            thana_id = thana['id']
            cc_id = thana['city_corp_id']
            
            unified['thanas'][thana_id] = {
                "name": thana['name'],
                "bn_name": thana['bn_name'],
                "cityCorporationId": cc_id
            }
            
            if cc_id in unified['city_corporations']:
                unified['city_corporations'][cc_id]['thanaIds'].append(thana_id)
        
        # Build upazilas
        for upazila in self.regular_data['upazilas']:
            upz_id = upazila['id']
            dist_id = upazila['district_id']
            
            unified['upazilas'][upz_id] = {
                "name": upazila['name'],
                "bn_name": upazila['bn_name'],
                "districtId": dist_id,
                "unionIds": []
            }
            
            if dist_id in unified['districts']:
                unified['districts'][dist_id]['upazilaIds'].append(upz_id)
        
        # Build unions
        for union in self.regular_data['unions']:
            union_id = union['id']
            upz_id = union['upazilla_id']
            
            unified['unions'][union_id] = {
                "name": union['name'],
                "bn_name": union['bn_name'],
                "upazilaId": upz_id
            }
            
            if upz_id in unified['upazilas']:
                unified['upazilas'][upz_id]['unionIds'].append(union_id)
        
        # Save unified data
        os.makedirs("exports", exist_ok=True)
        with open("exports/bangladesh-location-unified.json", "w", encoding="utf-8") as f:
            json.dump(unified, f, ensure_ascii=False, indent=2)
        
        print("✓ Unified JSON exported: exports/bangladesh-location-unified.json")
        return unified
    
    def export_all(self):
        """Export all formats"""
        print("\n📦 Exporting Unified Bangladesh Location Data...")
        print("=" * 60)
        
        self.load_data()
        unified = self.export_unified_optimized()
        
        print("=" * 60)
        print("✓ Export Summary:")
        print(f"  - Divisions: {len(unified['divisions'])}")
        print(f"  - Districts: {len(unified['districts'])}")
        print(f"  - City Corporations: {len(unified['city_corporations'])}")
        print(f"  - Upazilas: {len(unified['upazilas'])}")
        print(f"  - Thanas: {len(unified['thanas'])}")
        print(f"  - Unions: {len(unified['unions'])}")
        print("=" * 60)

if __name__ == "__main__":
    exporter = UnifiedExporter()
    exporter.export_all()
