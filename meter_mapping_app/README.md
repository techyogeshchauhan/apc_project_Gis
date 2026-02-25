# 📍 Meter Location Mapping System

Ek complete web-based solution jo Excel file se meter locations ko interactive map pe visualize karta hai.

## ✨ Features

- 🗺️ **Interactive Map**: Leaflet.js based interactive mapping
- 📊 **Three Categories**: 
  - 🟢 **Consumers** (Green circles)
  - 🟠 **Distribution Transformers** (Orange squares)
  - 🟣 **Feeders** (Purple stars)
- 📤 **File Upload**: Drag & drop ya click karke Excel upload karo
- 🎨 **Beautiful UI**: Tailwind CSS se modern aur clean design
- 🔄 **Toggle Layers**: Individual categories ko show/hide karo
- 📱 **Responsive**: Mobile aur desktop dono pe kaam karta hai
- ℹ️ **Detailed Popups**: Har marker pe click karke details dekho

## 📋 Excel File Format

Aapki Excel file me 3 sheets hone chahiye:

### Sheet 1: Consumer
Columns: `Meter Serial Number`, `Zone Name`, `Circle Name`, `Division Name`, `Substation Name`, `Fdr Code`, `DT Code`, `Meter Latitude`, `Meter Longitude`

### Sheet 2: DT
Columns: `DT ID`, `DT Name`, `Zone Name`, `Circle Name`, `Division Name`, `Substation Name`, `DT Latitude`, `DT Longitude`, `DT Meter Serial Number`

### Sheet 3: Feeder
Columns: `Feeder ID`, `Feeder Name`, `Zone Name`, `Circle Name`, `Division Name`, `Substation Name`, `Feeder Latitude`, `Feeder Longitude`, `Feeder Meter Serial Number`

## 🚀 Installation & Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Application
```bash
python app.py
```

### Step 3: Open Browser
Browser me jaake yeh URL kholo:
```
http://localhost:5000
```

## 📖 How to Use

1. **File Upload**: 
   - "Drop Excel file here" pe apni .xlsx file drag karo
   - Ya click karke file select karo
   
2. **Process**: 
   - "Upload & Process" button pe click karo
   - Application file ko process karega

3. **View Map**: 
   - Map automatically load hoga with all locations
   - Statistics cards me total counts dikhenge
   
4. **Interact**: 
   - Map ko zoom in/out karo
   - Markers pe click karke details dekho
   - Toggle buttons se categories on/off karo

## 🎯 Marker Symbols

- **🟢 Green Circle**: Consumer meters
- **🟠 Orange Square**: Distribution Transformers (DT)
- **🟣 Purple Star**: Feeders

## 🔧 Technical Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, Tailwind CSS
- **Mapping**: Leaflet.js
- **Data Processing**: Pandas, OpenPyXL

## 📁 Project Structure

```
meter_mapping_app/
├── app.py                 # Flask application
├── requirements.txt       # Dependencies
├── templates/
│   └── index.html        # Main HTML template
└── uploads/              # Temporary file storage
```

## 🎨 UI Features

- **Gradient Background**: Blue to Indigo gradient
- **Cards with Stats**: Real-time counter for each category
- **Interactive Buttons**: Toggle visibility with visual feedback
- **Responsive Design**: Mobile-friendly layout
- **Loading Spinner**: Visual feedback during processing
- **Error Handling**: Clear error messages

## 🔒 Security Features

- File type validation (.xlsx, .xls only)
- File size limit (16MB max)
- Secure filename handling
- Automatic file cleanup after processing

## 💡 Tips

- Large files (>1000 markers) ke liye zoom out karke dekho
- Individual layers ko toggle karke specific data dekho
- Marker pe click karne se detailed popup milega
- Map ko drag karke move kar sakte ho

## 🐛 Troubleshooting

**Problem**: Map load nahi ho raha
- **Solution**: Internet connection check karo (Leaflet.js CDN se load hota hai)

**Problem**: File upload fail ho raha hai
- **Solution**: Check karo ki file .xlsx ya .xls format me hai aur 16MB se kam hai

**Problem**: Markers dikh nahi rahe
- **Solution**: Toggle buttons check karo, ho sakta hai layer hidden ho

## 📞 Support

Issues ya questions ke liye project repository pe issue create karo.

---

**Developed with ❤️ for easy meter location visualization**
