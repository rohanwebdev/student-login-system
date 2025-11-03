from flask import Flask, request, jsonify
from flask_cors import CORS
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import os

# Flask app
app = Flask(__name__)
CORS(app)

# Google Sheets setup
SCOPE = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
CREDS_FILE = r"C:\Users\Rohan\OneDrive\Desktop\student-login-system\python\backend\credentials.json"

if not os.path.exists(CREDS_FILE):
    raise FileNotFoundError(f"Credentials file not found: {CREDS_FILE}")

STUDENT_SHEET_ID = '1TKnYNu3k8lGa37s-ngKpxs2-NugV1Fm3KSPPe9gsb7g'
LOG_SHEET_ID = '1TqtwCnHfkt1uih5RUNNO68vDQoGkbJEs3No4Bufqz2o'

creds = ServiceAccountCredentials.from_json_keyfile_name(CREDS_FILE, SCOPE)
client = gspread.authorize(creds)

student_sheet = client.open_by_key(STUDENT_SHEET_ID).sheet1
log_sheet = client.open_by_key(LOG_SHEET_ID).sheet1

# Verify student credentials
def verify_student(name, roll, batch):
    rows = student_sheet.get_all_records()
    for row in rows:
        if str(row['Roll']) == str(roll) and row['Name'] == name and str(row['Batch']) == str(batch):
            return True
    return False

# Log login
def log_login(name, roll, batch):
    timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    log_sheet.append_row([roll, name, batch, timestamp])

# Flask route
@app.route('/verify', methods=['POST'])
def verify():
    data = request.get_json()
    name = data.get("name")
    roll = data.get("roll")
    batch = data.get("batch")

    if verify_student(name, roll, batch):
        log_login(name, roll, batch)
        return jsonify({"success": True, "message": "Login Successful"})
    else:
        return jsonify({"success": False, "message": "Invalid Credentials"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
