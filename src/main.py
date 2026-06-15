from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import sqlite3  # <-- NEW: To read our database
from src.database import save_prediction  # <-- NEW: Import our save function

app = FastAPI(
    title="MedInsight API",
    description="Medical Intelligence & Record Classifier",
    version="0.1.0"
)

print("Loading AI Model...")
model = joblib.load("src/models/symptom_classifier.pkl")

class PatientRecord(BaseModel):
    patient_id: str
    symptoms: str
    age: int

@app.get("/")
def health_check():
    return {"system_status": "Healthy", "message": "MedInsight API is running perfectly."}

@app.post("/analyze")
def analyze_record(record: PatientRecord):
    prediction_array = model.predict([record.symptoms])
    ai_severity = prediction_array[0]

    # NEW: Save the patient data and the AI's decision to SQL!
    save_prediction(record.patient_id, record.symptoms, record.age, ai_severity)

    return {
        "patient_id": record.patient_id,
        "assessed_severity": ai_severity,
        "status": "Saved to database"
    }

# NEW: A route to open the filing cabinet and view all records
@app.get("/records")
def get_all_records():
    # 1. Connect to the database
    conn = sqlite3.connect("data/patients.db")
    cursor = conn.cursor()
    
    # 2. Write an SQL query to grab everything (*) from the predictions table
    cursor.execute("SELECT * FROM predictions")
    rows = cursor.fetchall()  # Fetch all the results
    
    conn.close()
    return {"total_records": len(rows), "data": rows}