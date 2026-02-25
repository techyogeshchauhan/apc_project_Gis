# 📍 Meter Location Mapping System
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

