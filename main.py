from flask import Flask, request, jsonify, render_template
import pandas as pd
from datetime import datetime

app = Flask(__name__)

FILE_PATH = "Diwali Database.xlsx"  # ✅ Use consistent file name


def load_data():
    """Helper function to load fresh data every time."""
    df = pd.read_excel(FILE_PATH)
    df.columns = df.columns.str.strip()
    df = df.loc[:, ~df.columns.duplicated()]
    df = df.fillna('') 
    df = df.astype(str)
    df['Employee Number'] = df['Employee Number'].astype(str).str.extract(r'(\d+)', expand=False).fillna('')
    
    if 'Status' not in df.columns:
        df['Status'] = 'Not Issued'
    if 'Remarks' not in df.columns:
        df['Remarks'] = ''
    return df


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/search')
def search():
    df = load_data()  # ✅ Always load fresh data
    query = request.args.get('query', '')

    if not query:
        return jsonify({"found": False, "message": "No query provided."})

    mask = df['Employee Name'].str.contains(query, case=False) | df['Employee Number'].str.contains(query, case=False)
    results = df[mask]

    if results.empty:
        return jsonify({"found": False, "message": "Employee not found."})

    emp = results.iloc[0]

    return jsonify({
        "found": True,
        "Name": emp['Employee Name'],
        "EmployeeID": emp['Employee Number'],
        "Department": emp['Department Name'],
        "Email": emp['Business Email'],
        "Remarks": emp.get('Remarks', '')
    })


@app.route('/mark_issued', methods=['POST'])
def mark_issued():
    emp_id = request.json.get('EmployeeID')
    remarks = request.json.get('Remarks', '')

    if not emp_id:
        return jsonify({"success": False, "message": "Employee ID missing."})

    # ✅ Reload before updating
    df = load_data()

    mask = df['Employee Number'] == str(emp_id)
    if not mask.any():
        return jsonify({"success": False, "message": "Employee not found."})

    # Update status and timestamp
    df.loc[mask, 'Status'] = 'Issued'
    df.loc[mask, 'Timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    df.loc[mask, 'Remarks'] = remarks

    # ✅ Save updated data
    df.to_excel(FILE_PATH, index=False)

    return jsonify({"success": True, "message": "Marked as issued."})
    

if __name__ == "__main__":
    app.run(debug=True)
