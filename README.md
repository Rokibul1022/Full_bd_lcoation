# 🇧🇩 Bangladesh Location Data System for Order Management

Complete Bangladesh administrative location data system with **City Corporation Support** for Order Management and E-commerce platforms.

## 📊 Data Coverage

- ✅ **8 Divisions** (বিভাগ)
- ✅ **64 Districts** (জেলা)
- ✅ **11 City Corporations** (সিটি কর্পোরেশন)
  - DNCC (Dhaka North) - 18 Thanas
  - DSCC (Dhaka South) - 18 Thanas
  - Chattogram, Khulna, Rajshahi, Sylhet, Barishal, Rangpur, Cumilla, Gazipur, Narayanganj
- ✅ **494 Upazilas** (উপজেলা)
- ✅ **44 Thanas** (থানা) - for city corporations
- ✅ **4,540 Unions** (ইউনিয়ন)

## 🎯 Key Features

### Smart Location Selection
- **City Areas**: Division → District → City Corporation → Thana
- **Rural Areas**: Division → District → Upazila → Union
- Automatic detection of city corporation areas
- Bilingual support (English + Bangla)

### Complete Order Form
- Customer information collection
- Product details with pricing
- Smart location dropdown (city/rural auto-detection)
- Real-time order summary calculation
- Mobile-responsive design

## 📁 Project Structure

```
bangladesh-location-project/
├── scraper.py                      # Data scraper from GitHub source
├── city_corps.py                   # City corporation data builder
├── cleaner.py                      # Data cleaner & normalizer
├── validator.py                    # Data integrity validator
├── unified_exporter.py             # Unified data exporter
├── order-form-complete.html        # Complete order form (SINGLE FILE)
├── order-location-demo.html        # Location selector demo
├── data/
│   ├── raw/                        # Raw scraped data
│   ├── cleaned/                    # Cleaned data
│   ├── city_corps/                 # City corporation data
│   └── validation-report.txt       # Validation report
└── exports/
    └── bangladesh-location-unified.json  # Final optimized JSON
```

## 🚀 Quick Start

### 1. Scrape Data
```bash
python3 scraper.py
```
Fetches all location data from github.com/nuhil/bangladesh-geocode

### 2. Build City Corporation Data
```bash
python3 city_corps.py
```
Creates DNCC, DSCC and other city corporation data with thanas

### 3. Clean Data
```bash
python3 cleaner.py
```
Normalizes names (Chittagong → Chattogram, etc.)

### 4. Validate Data
```bash
python3 validator.py
```
Validates all relationships and generates report

### 5. Export Unified Data
```bash
python3 unified_exporter.py
```
Creates the final unified JSON for your application

### 6. Use the Order Form
Open `order-form-complete.html` in your browser - it's a **SINGLE FILE** with everything embedded!

## 📦 JSON Structure (Unified)

```json
{
  "divisions": {
    "6": {
      "name": "Dhaka",
      "bn_name": "ঢাকা",
      "districtIds": ["47"]
    }
  },
  "districts": {
    "47": {
      "name": "Dhaka",
      "bn_name": "ঢাকা",
      "divisionId": "6",
      "hasCityCorporation": true,
      "cityCorporationIds": ["DNCC", "DSCC"],
      "upazilaIds": ["365", "366", ...]
    }
  },
  "city_corporations": {
    "DNCC": {
      "name": "Dhaka North City Corporation",
      "bn_name": "ঢাকা উত্তর সিটি কর্পোরেশন",
      "districtId": "47",
      "thanaIds": ["DNCC_T1", "DNCC_T2", ...]
    }
  },
  "thanas": {
    "DNCC_T1": {
      "name": "Mirpur",
      "bn_name": "মিরপুর",
      "cityCorporationId": "DNCC"
    }
  },
  "upazilas": {
    "365": {
      "name": "Savar",
      "bn_name": "সাভার",
      "districtId": "47",
      "unionIds": [...]
    }
  },
  "unions": {
    "1": {
      "name": "Subil",
      "bn_name": "সুবিল",
      "upazilaId": "1"
    }
  }
}
```

## 💻 Frontend Integration

### Complete Order Form (Single File)
The `order-form-complete.html` is a **complete standalone file** that includes:
- Customer information form
- Product details with pricing
- Smart location dropdowns (auto-detects city/rural)
- Real-time order summary
- Mobile responsive design
- All JavaScript embedded

Just open it in a browser - no server needed for demo!

### City Corporation Detection Logic

```javascript
// Check if district has city corporation
const district = locationData.districts[districtId];

if (district.hasCityCorporation && district.cityCorporationIds.length > 0) {
    // City area - show city corporation → thana
    showCityFields();
    populateCityCorporations(district.cityCorporationIds);
} else {
    // Rural area - show upazila → union
    showRegularFields();
    populateUpazilas(district.upazilaIds);
}
```

## 🏙️ City Corporations Included

### Dhaka
- **DNCC** (Dhaka North) - 18 Thanas
  - Mirpur, Pallabi, Kafrul, Cantonment, Uttara, Uttara West, Turag, Dakshinkhan, Uttarkhan, Gulshan, Banani, Mohakhali, Tejgaon, Tejgaon Industrial Area, Badda, Vatara, Biman Bandar, Khilkhet

- **DSCC** (Dhaka South) - 18 Thanas
  - Motijheel, Paltan, Ramna, Shahbag, Dhanmondi, Mohammadpur, Hazaribagh, Lalbagh, Kotwali, Sutrapur, Wari, Gendaria, Jatrabari, Demra, Shyampur, Kadamtali, Sabujbagh, Khilgaon

### Other Major Cities
- **Chattogram City Corporation** (8 Thanas)
- Khulna, Rajshahi, Sylhet, Barishal, Rangpur
- Cumilla, Gazipur, Narayanganj

## 🔧 Use Cases

### E-commerce Platforms
- Customer shipping address selection
- Store location management
- Delivery zone configuration

### Order Management Systems
- Order delivery location
- Customer address book
- Logistics planning

### Service Platforms
- Service area selection
- Provider location
- Coverage area mapping

## 📊 Data Validation Report

```
============================================================
BANGLADESH LOCATION DATA VALIDATION REPORT
============================================================

DATA SUMMARY:
  - Total Divisions: 8
  - Total Districts: 64
  - Total Upazilas: 494
  - Total Unions: 4540
  - Total City Corporations: 11
  - Total Thanas: 44

✓ NO ERRORS FOUND

VALIDATION STATUS: PASSED ✓
============================================================
```

## 🎨 Frontend Features

- ✅ Responsive design (mobile-friendly)
- ✅ Real-time cascading dropdowns
- ✅ Bilingual display (English + Bangla)
- ✅ Smart field visibility (city vs rural)
- ✅ Visual indicators for city areas (🏙️)
- ✅ No page reload required
- ✅ Fast performance (optimized JSON)
- ✅ Order summary with real-time calculation
- ✅ Form validation

## 📝 Data Source

Primary data source: [github.com/nuhil/bangladesh-geocode](https://github.com/nuhil/bangladesh-geocode)

City corporation data: Compiled from official government sources and validated against:
- Bangladesh City Corporation websites
- Local Government Division data
- Official administrative records

## 🔄 Updates

To update the data:

1. Run scraper to fetch latest data
2. Rebuild city corporation data if needed
3. Run cleaner and validator
4. Export unified data
5. Test with the order form

## 📄 License

This project uses publicly available administrative data from Bangladesh government sources.

## 🤝 Contributing

Contributions welcome! Please:
1. Verify data accuracy with official sources
2. Test cascading dropdowns thoroughly
3. Maintain bilingual support
4. Update validation tests

## 📞 Support

For issues or questions:
- Check validation report for data integrity
- Test with the demo HTML files
- Verify JSON structure matches documentation

---

**Built for Bangladesh Order Management Systems** 🇧🇩

*Complete, Validated, Production-Ready*

## 🎯 Quick Demo

1. Open `order-form-complete.html` in any browser
2. Fill in customer details
3. Select location (try Dhaka to see city corporation dropdown)
4. Add product details
5. See real-time order summary
6. Submit order!

**No installation, no dependencies, just open and use!** 🚀
