#!/usr/bin/env python3
"""
Bangladesh Location Data Validator
Validates data integrity and relationships
"""

import json

class BangladeshDataValidator:
    def __init__(self):
        self.errors = []
        self.warnings = []
    
    def validate(self):
        """Validate the cleaned data"""
        print("\n✅ Starting Data Validation...")
        print("=" * 60)
        
        # Load cleaned data
        with open("data/cleaned/bangladesh-cleaned.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        divisions = {d['id']: d for d in data['divisions']}
        districts = {d['id']: d for d in data['districts']}
        upazilas = {u['id']: u for u in data['upazilas']}
        unions = {u['id']: u for u in data['unions']}
        
        # Validate districts belong to divisions
        for district in data['districts']:
            if district['division_id'] not in divisions:
                self.errors.append(f"District {district['name']} has invalid division_id: {district['division_id']}")
        
        # Validate upazilas belong to districts
        for upazila in data['upazilas']:
            if upazila['district_id'] not in districts:
                self.errors.append(f"Upazila {upazila['name']} has invalid district_id: {upazila['district_id']}")
        
        # Validate unions belong to upazilas
        for union in data['unions']:
            if union['upazilla_id'] not in upazilas:
                self.errors.append(f"Union {union['name']} has invalid upazilla_id: {union['upazilla_id']}")
        
        # Check for duplicates
        division_ids = [d['id'] for d in data['divisions']]
        if len(division_ids) != len(set(division_ids)):
            self.errors.append("Duplicate division IDs found")
        
        district_ids = [d['id'] for d in data['districts']]
        if len(district_ids) != len(set(district_ids)):
            self.errors.append("Duplicate district IDs found")
        
        # Generate report
        self.generate_report(data)
        
        return len(self.errors) == 0
    
    def generate_report(self, data):
        """Generate validation report"""
        report = []
        report.append("=" * 60)
        report.append("BANGLADESH LOCATION DATA VALIDATION REPORT")
        report.append("=" * 60)
        report.append("")
        report.append("DATA SUMMARY:")
        report.append(f"  - Total Divisions: {len(data['divisions'])}")
        report.append(f"  - Total Districts: {len(data['districts'])}")
        report.append(f"  - Total Upazilas: {len(data['upazilas'])}")
        report.append(f"  - Total Unions: {len(data['unions'])}")
        report.append("")
        
        if self.errors:
            report.append("ERRORS FOUND:")
            for error in self.errors:
                report.append(f"  ✗ {error}")
            report.append("")
        else:
            report.append("✓ NO ERRORS FOUND")
            report.append("")
        
        if self.warnings:
            report.append("WARNINGS:")
            for warning in self.warnings:
                report.append(f"  ⚠ {warning}")
            report.append("")
        
        report.append("VALIDATION STATUS: " + ("PASSED ✓" if not self.errors else "FAILED ✗"))
        report.append("=" * 60)
        
        # Print report
        for line in report:
            print(line)
        
        # Save report
        with open("data/validation-report.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(report))
        
        print(f"\n✓ Validation report saved to data/validation-report.txt")

if __name__ == "__main__":
    validator = BangladeshDataValidator()
    validator.validate()
