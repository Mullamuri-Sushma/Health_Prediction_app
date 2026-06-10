import sqlite3

def create_table():

    conn = sqlite3.connect(
        "patients.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT,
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


def insert_patient(
        fullname,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks):

    conn = sqlite3.connect(
        "patients.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients
    (fullname,dob,email,
    glucose,haemoglobin,
    cholesterol,remarks)
    VALUES(?,?,?,?,?,?,?)
    """,
    (
        fullname,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
    ))

    conn.commit()
    conn.close()


def get_patients():

    conn = sqlite3.connect(
        "patients.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients"
    )

    rows = cursor.fetchall()

    conn.close()

    return rows


def update_patient(
        id,
        fullname,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks):

    conn = sqlite3.connect(
        "patients.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    UPDATE patients
    SET fullname=?,
        dob=?,
        email=?,
        glucose=?,
        haemoglobin=?,
        cholesterol=?,
        remarks=?
    WHERE id=?
    """,
    (
        fullname,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks,
        id
    ))

    conn.commit()
    conn.close()


def delete_patient(id):

    conn = sqlite3.connect(
        "patients.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()