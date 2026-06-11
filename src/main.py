from fastapi import FastAPI
from pydantic import BaseModel  # <-- NEW: Imports the data validator

app = FastAPI(
    title="MedInsight API",
    description="Medical Intelligence & Record Classifier",
    version="0.1.0"
)

# NEW: Define what the "Patient Clipboard" must look like
class PatientRecord(BaseModel):
    patient_id: str
    symptoms: str
    age: int

@app.get("/")
def health_check():
    return {"system_status": "Healthy", "message": "MedInsight API is running perfectly."}

# NEW: Create a door to receive the clipboard
@app.post("/analyze")
def analyze_record(record: PatientRecord):
    # Later, our Machine Learning model goes here!
    # For now, we just acknowledge receipt.
    return {
        "status": "Success",
        "message": f"Analyzing symptoms for patient {record.patient_id}",
        "received_data": record
    }