#!/usr/bin/env python3
"""
Bangladesh Location Data Exporter
Exports data in multiple formats (JSON, SQL, CSV)
"""

import json
import csv
import os

class BangladeshDataExporter:
    def __init__(self):
        self.data = None
    
    def load_data(self):
        """Load cleaned data"""
        with open("data/cleaned/bangladesh-cleaned.json", "r", encoding="utf-8") as f:
            self.data = json.load(f)
    
    def export_full_json(self):
        """Export full JSON"""
        os.makedirs("exports", exist_ok=True)
        with open("exports/bangladesh-location-full.json", "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        print("✓ Full JSON exported: exports/bangladesh-location-full.json")
    
    def export_optimized_json(self):
        """Export optimized JSON for frontend"""
        optimized = {
            "divisions": {},
            "districts": {},
            "upazilas": {},
            "unions": {}
        }
        
        # Build optimized structure
        for division in self.data['divisions']:
            div_id = division['id']
            optimized['divisions'][div_id] = {
                "name": division['name'],
                "bn_name": division['bn_name'],
                "districtIds": []
            }
        
        for district in self.data['districts']:
            dist_id = district['id']
            div_id = district['division_id']
            optimized['districts'][dist_id] = {
                "name": district['name'],
                "bn_name": district['bn_name'],
                "divisionId": div_id,
                "upazilaIds": []
            }
            if div_id in optimized['divisions']:
                optimized['divisions'][div_id]['districtIds'].append(dist_id)
        
        for upazila in self.data['upazilas']:
            upz_id = upazila['id']
            dist_id = upazila['district_id']
            optimized['upazilas'][upz_id] = {
                "name": upazila['name'],
                "bn_name": upazila['bn_name'],
                "districtId": dist_id,
                "unionIds": []
            }
            if dist_id in optimized['districts']:
                optimized['districts'][dist_id]['upazilaIds'].append(upz_id)
        
        for union in self.data['unions']:
            union_id = union['id']
            upz_id = union['upazilla_id']
            optimized['unions'][union_id] = {
                "name": union['name'],
                "bn_name": union['bn_name'],
                "upazilaId": upz_id
            }
            if upz_id in optimized['upazilas']:
                optimized['upazilas'][upz_id]['unionIds'].append(union_id)
        
        with open("exports/bangladesh-location-optimized.json", "w", encoding="utf-8") as f:
            json.dump(optimized, f, ensure_ascii=False, indent=2)
        print("✓ Optimized JSON exported: exports/bangladesh-location-optimized.json")
    
    def export_sql(self):
        """Export SQL schema and data"""
        sql = []
        
        # Create tables
        sql.append("-- Bangladesh Location Database Schema")
        sql.append("-- Generated for Order Management System\n")
        
        sql.append("CREATE TABLE IF NOT EXISTS divisions (")
        sql.append("  id VARCHAR(10) PRIMARY KEY,")
        sql.append("  name VARCHAR(100) NOT NULL,")
        sql.append("  bn_name VARCHAR(100) NOT NULL,")
        sql.append("  url VARCHAR(255)")
        sql.append(");\n")
        
        sql.append("CREATE TABLE IF NOT EXISTS districts (")
        sql.append("  id VARCHAR(10) PRIMARY KEY,")
        sql.append("  division_id VARCHAR(10) NOT NULL,")
        sql.append("  name VARCHAR(100) NOT NULL,")
        sql.append("  bn_name VARCHAR(100) NOT NULL,")
        sql.append("  lat VARCHAR(20),")
        sql.append("  lon VARCHAR(20),")
        sql.append("  url VARCHAR(255),")
        sql.append("  FOREIGN KEY (division_id) REFERENCES divisions(id)")
        sql.append(");\n")
        
        sql.append("CREATE TABLE IF NOT EXISTS upazilas (")
        sql.append("  id VARCHAR(10) PRIMARY KEY,")
        sql.append("  district_id VARCHAR(10) NOT NULL,")
        sql.append("  name VARCHAR(100) NOT NULL,")
        sql.append("  bn_name VARCHAR(100) NOT NULL,")
        sql.append("  url VARCHAR(255),")
        sql.append("  FOREIGN KEY (district_id) REFERENCES districts(id)")
        sql.append(");\n")
        
        sql.append("CREATE TABLE IF NOT EXISTS unions (")
        sql.append("  id VARCHAR(10) PRIMARY KEY,")
        sql.append("  upazilla_id VARCHAR(10) NOT NULL,")
        sql.append("  name VARCHAR(100) NOT NULL,")
        sql.append("  bn_name VARCHAR(100) NOT NULL,")
        sql.append("  url VARCHAR(255),")
        sql.append("  FOREIGN KEY (upazilla_id) REFERENCES upazilas(id)")
        sql.append(");\n")
        
        # Insert data
        sql.append("-- Insert Divisions")
        for div in self.data['divisions']:
            sql.append(f"INSERT INTO divisions (id, name, bn_name, url) VALUES ('{div['id']}', '{div['name'].replace(\"'\", \"''\")}', '{div['bn_name'].replace(\"'\", \"''\")}', '{div.get('url', '')}');")
        
        sql.append("\n-- Insert Districts")
        for dist in self.data['districts']:
            sql.append(f"INSERT INTO districts (id, division_id, name, bn_name, lat, lon, url) VALUES ('{dist['id']}', '{dist['division_id']}', '{dist['name'].replace(\"'\", \"''\")}', '{dist['bn_name'].replace(\"'\", \"''\")}', '{dist.get('lat', '')}', '{dist.get('lon', '')}', '{dist.get('url', '')}');")
        
        sql.append("\n-- Insert Upazilas")
        for upz in self.data['upazilas']:
            sql.append(f"INSERT INTO upazilas (id, district_id, name, bn_name, url) VALUES ('{upz['id']}', '{upz['district_id']}', '{upz['name'].replace(\"'\", \"''\")}', '{upz['bn_name'].replace(\"'\", \"''\")}', '{upz.get('url', '')}');")
        
        sql.append("\n-- Insert Unions (First 100 for demo)")
        for union in self.data['unions'][:100]:
            sql.append(f"INSERT INTO unions (id, upazilla_id, name, bn_name, url) VALUES ('{union['id']}', '{union['upazilla_id']}', '{union['name'].replace(\"'\", \"''\")}', '{union['bn_name'].replace(\"'\", \"''\")}', '{union.get('url', '')}');")
        
        with open("exports/bangladesh-location.sql", "w", encoding="utf-8") as f:
            f.write("\n".join(sql))
        print("✓ SQL exported: exports/bangladesh-location.sql")
    
    def export_csv(self):
        """Export CSV files"""
        # Divisions CSV
        with open("exports/divisions.csv", "w", encoding="utf-8", newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['id', 'name', 'bn_name', 'url'])
            writer.writeheader()
            writer.writerows(self.data['divisions'])
        
        # Districts CSV
        with open("exports/districts.csv", "w", encoding="utf-8", newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['id', 'division_id', 'name', 'bn_name', 'lat', 'lon', 'url'])
            writer.writeheader()
            writer.writerows(self.data['districts'])
        
        # Upazilas CSV
        with open("exports/upazilas.csv", "w", encoding="utf-8", newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['id', 'district_id', 'name', 'bn_name', 'url'])
            writer.writeheader()
            writer.writerows(self.data['upazilas'])
        
        # Unions CSV
        with open("exports/unions.csv", "w", encoding="utf-8", newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['id', 'upazilla_id', 'name', 'bn_name', 'url'])
            writer.writeheader()
            writer.writerows(self.data['unions'])
        
        print("✓ CSV files exported: exports/divisions.csv, districts.csv, upazilas.csv, unions.csv")
    
    def export_all(self):
        """Export all formats"""
        print("\n📦 Starting Data Export...")
        print("=" * 60)
        
        self.load_data()
        self.export_full_json()
        self.export_optimized_json()
        self.export_sql()
        self.export_csv()
        
        print("=" * 60)
        print("✓ All exports completed successfully!")

if __name__ == "__main__":
    exporter = BangladeshDataExporter()
    exporter.export_all()
