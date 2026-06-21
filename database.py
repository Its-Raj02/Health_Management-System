import sqlite3


# Database Connection
def connect_db():
    conn = sqlite3.connect("patients.db")
    return conn


# Create Table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT,
        dob TEXT,
        email TEXT,
        glucose REAL,
        haemoglobin REAL,
        cholesterol REAL,
        remarks TEXT
    )
    """)

    conn.commit()
    conn.close()


# Add Patient
def add_patient(full_name, dob, email, glucose,
                haemoglobin, cholesterol, remarks):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients(
    full_name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks
    )

    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,

    (full_name,
     dob,
     email,
     glucose,
     haemoglobin,
     cholesterol,
     remarks)
    )

    conn.commit()
    conn.close()


# View Patients
def view_patients():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")

    data = cursor.fetchall()

    conn.close()

    return data


# Update Patient
def update_patient(id,
                   full_name,
                   dob,
                   email,
                   glucose,
                   haemoglobin,
                   cholesterol,
                   remarks):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE patients

    SET
    full_name=?,
    dob=?,
    email=?,
    glucose=?,
    haemoglobin=?,
    cholesterol=?,
    remarks=?

    WHERE id=?
    """,

    (
        full_name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks,
        id
    )
    )

    conn.commit()
    conn.close()


# Delete Patient
def delete_patient(id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

def get_patient_by_id(id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE id=?",
        (id,)
    )

    patient = cursor.fetchone()

    conn.close()

    return patient