import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
import joblib
import os

print("1. Loading the textbook (data)...")
# Read the CSV file into a Pandas DataFrame (like a digital Excel sheet)
df = pd.read_csv("data/symptoms.csv")

# X is our input (the questions), y is our target (the answers)
X = df['symptoms']
y = df['severity']

print("2. Building the AI architecture...")
# Create an assembly line: first translate text to math, then guess the severity
model = make_pipeline(
    TfidfVectorizer(),
    RandomForestClassifier(random_state=42)
)

print("3. Training the brain...")
# The .fit() command is where the actual learning happens
model.fit(X, y)

print("4. Saving the trained model...")
# Create a folder called 'models' inside 'src' if it doesn't exist
os.makedirs("src/models", exist_ok=True)

# Freeze the trained brain into a file
joblib.dump(model, "src/models/symptom_classifier.pkl")

print("Success! The AI model is trained and saved as symptom_classifier.pkl")