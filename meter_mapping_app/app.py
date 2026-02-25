from flask import Flask, render_template, request, jsonify
import pandas as pd
import os
import random
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'xlsx', 'xls'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def safe_offset(lat, lng, used_coords):
    """
    Prevent overlapping markers by adding slight offset
    """
    key = (lat, lng)
    if key in used_coords:
        lat += random.uniform(-0.00008, 0.00008)
        lng += random.uniform(-0.00008, 0.00008)
    used_coords.add((lat, lng))
    return lat, lng


def parse_excel_file(filepath):
    result = {'consumers': [], 'dts': [], 'feeders': []}
    used_coords = set()

    try:
        # Read all sheets at once and close the file immediately
        consumer_df = None
        dt_df = None
        feeder_df = None
        
        try:
            consumer_df = pd.read_excel(filepath, sheet_name='Consumer', engine='openpyxl')
        except:
            pass
            
        try:
            dt_df = pd.read_excel(filepath, sheet_name='DT', engine='openpyxl')
        except:
            pass
            
        try:
            feeder_df = pd.read_excel(filepath, sheet_name='Feeder', engine='openpyxl')
        except:
            pass

        # ---------------- CONSUMER ----------------
        if consumer_df is not None:
            for _, row in consumer_df.iterrows():
                lat = row.get('Meter Latitude')
                lng = row.get('Meter Longitude')

                if pd.notna(lat) and pd.notna(lng):
                    lat, lng = safe_offset(float(lat), float(lng), used_coords)

                    result['consumers'].append({
                        'name': str(row.get('Meter Serial Number', 'Unknown')),
                        'lat': lat,
                        'lng': lng,
                        'zone': str(row.get('Zone Name', '')),
                        'division': str(row.get('Division Name', '')),
                        'substation': str(row.get('Substation Name', ''))
                    })

        # ---------------- DT ----------------
        if dt_df is not None:
            for _, row in dt_df.iterrows():
                lat = row.get('DT Latitude')
                lng = row.get('DT Longitude')

                if pd.notna(lat) and pd.notna(lng):
                    lat, lng = safe_offset(float(lat), float(lng), used_coords)

                    result['dts'].append({
                        'name': str(row.get('DT Name', 'Unknown')),
                        'lat': lat,
                        'lng': lng,
                        'serial': str(row.get('DT Meter Serial Number', '')),
                        'zone': str(row.get('Zone Name', '')),
                        'division': str(row.get('Division Name', '')),
                        'substation': str(row.get('Substation Name', ''))
                    })

        # ---------------- FEEDER ----------------
        if feeder_df is not None:
            for _, row in feeder_df.iterrows():
                lat = row.get('Feeder Latitude')
                lng = row.get('Feeder Longitude')

                if pd.notna(lat) and pd.notna(lng):
                    lat, lng = safe_offset(float(lat), float(lng), used_coords)

                    result['feeders'].append({
                        'name': str(row.get('Feeder Name', 'Unknown')),
                        'lat': lat,
                        'lng': lng,
                        'serial': str(row.get('Feeder Meter Serial Number', '')),
                        'zone': str(row.get('Zone Name', '')),
                        'division': str(row.get('Division Name', '')),
                        'substation': str(row.get('Substation Name', ''))
                    })

        return result

    except Exception as e:
        raise Exception(f"Excel Parsing Error: {str(e)}")


@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/map')
def map_view():
    return render_template('map.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type'}), 400

    filepath = None
    try:
        from datetime import datetime
        import time
        
        # Unique filename with timestamp to avoid conflicts
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        filename = f"{timestamp}_{secure_filename(file.filename)}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Save file
        file.save(filepath)
        
        # Small delay to ensure file is written
        time.sleep(0.2)
        
        # Parse the file
        data = parse_excel_file(filepath)
        
        # Try to delete file with retries
        for attempt in range(5):
            try:
                time.sleep(0.2)
                if os.path.exists(filepath):
                    os.remove(filepath)
                break
            except Exception as del_error:
                if attempt == 4:
                    print(f"Warning: Could not delete {filepath}: {del_error}")
                time.sleep(0.3)

        return jsonify({
            'success': True,
            'data': data,
            'stats': {
                'consumers': len(data['consumers']),
                'dts': len(data['dts']),
                'feeders': len(data['feeders'])
            }
        })

    except Exception as e:
        # Try to clean up file on error
        if filepath and os.path.exists(filepath):
            try:
                import time
                time.sleep(0.3)
                os.remove(filepath)
            except:
                pass
        
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)