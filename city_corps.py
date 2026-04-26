#!/usr/bin/env python3
"""
Bangladesh City Corporation Data
Handles DNCC, DSCC and other city corporations with Thana/Ward structure
"""

import json
import os

class CityCorpDataBuilder:
    def __init__(self):
        self.city_data = {
            "city_corporations": [],
            "thanas": [],
            "wards": []
        }
    
    def build_dhaka_data(self):
        """Build Dhaka City Corporation data (DNCC & DSCC)"""
        
        # Dhaka North City Corporation (DNCC)
        dncc = {
            "id": "DNCC",
            "name": "Dhaka North City Corporation",
            "bn_name": "ঢাকা উত্তর সিটি কর্পোরেশন",
            "district_id": "47",  # Dhaka district
            "type": "city_corporation"
        }
        
        # Dhaka South City Corporation (DSCC)
        dscc = {
            "id": "DSCC",
            "name": "Dhaka South City Corporation",
            "bn_name": "ঢাকা দক্ষিণ সিটি কর্পোরেশন",
            "district_id": "47",  # Dhaka district
            "type": "city_corporation"
        }
        
        self.city_data["city_corporations"].extend([dncc, dscc])
        
        # DNCC Thanas
        dncc_thanas = [
            {"id": "DNCC_T1", "city_corp_id": "DNCC", "name": "Mirpur", "bn_name": "মিরপুর"},
            {"id": "DNCC_T2", "city_corp_id": "DNCC", "name": "Pallabi", "bn_name": "পল্লবী"},
            {"id": "DNCC_T3", "city_corp_id": "DNCC", "name": "Kafrul", "bn_name": "কাফরুল"},
            {"id": "DNCC_T4", "city_corp_id": "DNCC", "name": "Cantonment", "bn_name": "ক্যান্টনমেন্ট"},
            {"id": "DNCC_T5", "city_corp_id": "DNCC", "name": "Uttara", "bn_name": "উত্তরা"},
            {"id": "DNCC_T6", "city_corp_id": "DNCC", "name": "Uttara West", "bn_name": "উত্তরা পশ্চিম"},
            {"id": "DNCC_T7", "city_corp_id": "DNCC", "name": "Turag", "bn_name": "তুরাগ"},
            {"id": "DNCC_T8", "city_corp_id": "DNCC", "name": "Dakshinkhan", "bn_name": "দক্ষিণখান"},
            {"id": "DNCC_T9", "city_corp_id": "DNCC", "name": "Uttarkhan", "bn_name": "উত্তরখান"},
            {"id": "DNCC_T10", "city_corp_id": "DNCC", "name": "Gulshan", "bn_name": "গুলশান"},
            {"id": "DNCC_T11", "city_corp_id": "DNCC", "name": "Banani", "bn_name": "বনানী"},
            {"id": "DNCC_T12", "city_corp_id": "DNCC", "name": "Mohakhali", "bn_name": "মহাখালী"},
            {"id": "DNCC_T13", "city_corp_id": "DNCC", "name": "Tejgaon", "bn_name": "তেজগাঁও"},
            {"id": "DNCC_T14", "city_corp_id": "DNCC", "name": "Tejgaon Industrial Area", "bn_name": "তেজগাঁও শিল্প এলাকা"},
            {"id": "DNCC_T15", "city_corp_id": "DNCC", "name": "Badda", "bn_name": "বাড্ডা"},
            {"id": "DNCC_T16", "city_corp_id": "DNCC", "name": "Vatara", "bn_name": "ভাটারা"},
            {"id": "DNCC_T17", "city_corp_id": "DNCC", "name": "Biman Bandar", "bn_name": "বিমান বন্দর"},
            {"id": "DNCC_T18", "city_corp_id": "DNCC", "name": "Khilkhet", "bn_name": "খিলক্ষেত"},
        ]
        
        # DSCC Thanas
        dscc_thanas = [
            {"id": "DSCC_T1", "city_corp_id": "DSCC", "name": "Motijheel", "bn_name": "মতিঝিল"},
            {"id": "DSCC_T2", "city_corp_id": "DSCC", "name": "Paltan", "bn_name": "পল্টন"},
            {"id": "DSCC_T3", "city_corp_id": "DSCC", "name": "Ramna", "bn_name": "রমনা"},
            {"id": "DSCC_T4", "city_corp_id": "DSCC", "name": "Shahbag", "bn_name": "শাহবাগ"},
            {"id": "DSCC_T5", "city_corp_id": "DSCC", "name": "Dhanmondi", "bn_name": "ধানমন্ডি"},
            {"id": "DSCC_T6", "city_corp_id": "DSCC", "name": "Mohammadpur", "bn_name": "মোহাম্মদপুর"},
            {"id": "DSCC_T7", "city_corp_id": "DSCC", "name": "Hazaribagh", "bn_name": "হাজারীবাগ"},
            {"id": "DSCC_T8", "city_corp_id": "DSCC", "name": "Lalbagh", "bn_name": "লালবাগ"},
            {"id": "DSCC_T9", "city_corp_id": "DSCC", "name": "Kotwali", "bn_name": "কোতোয়ালী"},
            {"id": "DSCC_T10", "city_corp_id": "DSCC", "name": "Sutrapur", "bn_name": "সূত্রাপুর"},
            {"id": "DSCC_T11", "city_corp_id": "DSCC", "name": "Wari", "bn_name": "ওয়ারী"},
            {"id": "DSCC_T12", "city_corp_id": "DSCC", "name": "Gendaria", "bn_name": "গেন্ডারিয়া"},
            {"id": "DSCC_T13", "city_corp_id": "DSCC", "name": "Jatrabari", "bn_name": "যাত্রাবাড়ী"},
            {"id": "DSCC_T14", "city_corp_id": "DSCC", "name": "Demra", "bn_name": "ডেমরা"},
            {"id": "DSCC_T15", "city_corp_id": "DSCC", "name": "Shyampur", "bn_name": "শ্যামপুর"},
            {"id": "DSCC_T16", "city_corp_id": "DSCC", "name": "Kadamtali", "bn_name": "কদমতলী"},
            {"id": "DSCC_T17", "city_corp_id": "DSCC", "name": "Sabujbagh", "bn_name": "সবুজবাগ"},
            {"id": "DSCC_T18", "city_corp_id": "DSCC", "name": "Khilgaon", "bn_name": "খিলগাঁও"},
        ]
        
        self.city_data["thanas"].extend(dncc_thanas + dscc_thanas)
    
    def build_other_city_corps(self):
        """Build other major city corporations"""
        
        other_corps = [
            {
                "id": "CCC",
                "name": "Chattogram City Corporation",
                "bn_name": "চট্টগ্রাম সিটি কর্পোরেশন",
                "district_id": "8",
                "type": "city_corporation"
            },
            {
                "id": "KCC",
                "name": "Khulna City Corporation",
                "bn_name": "খুলনা সিটি কর্পোরেশন",
                "district_id": "27",
                "type": "city_corporation"
            },
            {
                "id": "RCC",
                "name": "Rajshahi City Corporation",
                "bn_name": "রাজশাহী সিটি কর্পোরেশন",
                "district_id": "15",
                "type": "city_corporation"
            },
            {
                "id": "SCC",
                "name": "Sylhet City Corporation",
                "bn_name": "সিলেট সিটি কর্পোরেশন",
                "district_id": "36",
                "type": "city_corporation"
            },
            {
                "id": "BCC",
                "name": "Barishal City Corporation",
                "bn_name": "বরিশাল সিটি কর্পোরেশন",
                "district_id": "33",
                "type": "city_corporation"
            },
            {
                "id": "RpCC",
                "name": "Rangpur City Corporation",
                "bn_name": "রংপুর সিটি কর্পোরেশন",
                "district_id": "59",
                "type": "city_corporation"
            },
            {
                "id": "CmCC",
                "name": "Cumilla City Corporation",
                "bn_name": "কুমিল্লা সিটি কর্পোরেশন",
                "district_id": "1",
                "type": "city_corporation"
            },
            {
                "id": "GCC",
                "name": "Gazipur City Corporation",
                "bn_name": "গাজীপুর সিটি কর্পোরেশন",
                "district_id": "41",
                "type": "city_corporation"
            },
            {
                "id": "NCC",
                "name": "Narayanganj City Corporation",
                "bn_name": "নারায়ণগঞ্জ সিটি কর্পোরেশন",
                "district_id": "43",
                "type": "city_corporation"
            }
        ]
        
        self.city_data["city_corporations"].extend(other_corps)
        
        # Add sample thanas for Chattogram
        ccc_thanas = [
            {"id": "CCC_T1", "city_corp_id": "CCC", "name": "Kotwali", "bn_name": "কোতোয়ালী"},
            {"id": "CCC_T2", "city_corp_id": "CCC", "name": "Panchlaish", "bn_name": "পাঁচলাইশ"},
            {"id": "CCC_T3", "city_corp_id": "CCC", "name": "Double Mooring", "bn_name": "ডাবল মুরিং"},
            {"id": "CCC_T4", "city_corp_id": "CCC", "name": "Pahartali", "bn_name": "পাহাড়তলী"},
            {"id": "CCC_T5", "city_corp_id": "CCC", "name": "Khulshi", "bn_name": "খুলশী"},
            {"id": "CCC_T6", "city_corp_id": "CCC", "name": "Halishahar", "bn_name": "হালিশহর"},
            {"id": "CCC_T7", "city_corp_id": "CCC", "name": "Bayezid Bostami", "bn_name": "বায়েজিদ বোস্তামী"},
            {"id": "CCC_T8", "city_corp_id": "CCC", "name": "Chandgaon", "bn_name": "চান্দগাঁও"},
        ]
        
        self.city_data["thanas"].extend(ccc_thanas)
    
    def save_data(self):
        """Save city corporation data"""
        os.makedirs("data/city_corps", exist_ok=True)
        
        with open("data/city_corps/city-corporations.json", "w", encoding="utf-8") as f:
            json.dump(self.city_data, f, ensure_ascii=False, indent=2)
        
        print("\n🏙️  City Corporation Data Built")
        print("=" * 60)
        print(f"✓ City Corporations: {len(self.city_data['city_corporations'])}")
        print(f"✓ Thanas: {len(self.city_data['thanas'])}")
        print(f"✓ Data saved to: data/city_corps/city-corporations.json")
        print("=" * 60)
    
    def build_all(self):
        """Build all city corporation data"""
        self.build_dhaka_data()
        self.build_other_city_corps()
        self.save_data()
        return self.city_data

if __name__ == "__main__":
    builder = CityCorpDataBuilder()
    builder.build_all()
