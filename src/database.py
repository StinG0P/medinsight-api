import sqlite3

def init_db():
    # 1. Connect to the database file (it will create it if it doesn't exist)
    conn = sqlite3.connect("data/patients.db")
    cursor = conn.cursor()

    # 2. Write raw SQL to create our table
    # We define the column names and what type of data they hold (TEXT, INTEGER)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id TEXT,
            symptoms TEXT,
            age INTEGER,
            severity TEXT
        )
    ''')
    
    # 3. Save (commit) the changes and close the connection
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

def save_prediction(patient_id, symptoms, age, severity):
    # This function will be called by our API to insert new rows
    conn = sqlite3.connect("data/patients.db")
    cursor = conn.cursor()
    
    # SQL INSERT command to add a new row of data
    cursor.execute('''
        INSERT INTO predictions (patient_id, symptoms, age, severity)
        VALUES (?, ?, ?, ?)
    ''', (patient_id, symptoms, age, severity))
    
    conn.commit()
    conn.close()

# Run the initialization when this file is executed
if __name__ == "__main__":
    init_db()