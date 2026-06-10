
import streamlit as st
import pandas as pd
import re
from datetime import date

from database import *
from predict import predict_health

create_table()

st.set_page_config(
    page_title="MIRA Health Prediction",
    page_icon="🏥",
    layout="wide"
)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🏥 MIRA")
st.sidebar.write(
    "Medical Intelligence Robotic Automation"
)

menu = st.sidebar.radio(
    "Navigation",
    [
        "Add Patient",
        "View Records",
        "Update Record",
        "Delete Record"
    ]
)

# ---------------- HEADER ----------------

st.markdown("""
<h1 style='text-align:center'>
🏥 MIRA - Medical Intelligence Robotic Automation
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<h3 style='text-align:center'>
Health Prediction Application
</h3>
""", unsafe_allow_html=True)

st.markdown("---")

# =====================================================
# ADD PATIENT
# =====================================================

if menu == "Add Patient":

    st.subheader("Add Patient")

    fullname = st.text_input("Full Name")

    dob = st.date_input(
        "Date of Birth",
        value=date(1990, 1, 1),
        min_value=date(1950, 1, 1),
        max_value=date.today()
    )

    email = st.text_input("Email Address")

    glucose = st.number_input(
        "Glucose",
        min_value=0.0
    )

    haemoglobin = st.number_input(
        "Haemoglobin",
        min_value=0.0
    )

    cholesterol = st.number_input(
        "Cholesterol",
        min_value=0.0
    )

    if st.button("Predict & Save"):

        email_pattern = (
            r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        )

        if fullname.strip() == "":
            st.error("Enter Full Name")

        elif not re.fullmatch(
            email_pattern,
            email
        ):
            st.error(
                "Invalid Email Address"
            )

        else:

            prediction = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            insert_patient(
                fullname,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                prediction
            )

            st.success(
                "Patient Saved Successfully"
            )

            st.info(
                f"Prediction: {prediction}"
            )

# =====================================================
# VIEW RECORDS
# =====================================================

elif menu == "View Records":

    st.subheader(
        "Patient Records"
    )

    data = get_patients()

    if data:

        df = pd.DataFrame(
            data,
            columns=[
                "ID",
                "Name",
                "DOB",
                "Email",
                "Glucose",
                "Haemoglobin",
                "Cholesterol",
                "Remarks"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    else:
        st.warning(
            "No Records Found"
        )

# =====================================================
# UPDATE RECORD
# =====================================================

elif menu == "Update Record":

    st.subheader(
        "Update Patient"
    )

    data = get_patients()

    if data:

        ids = [
            row[0]
            for row in data
        ]

        selected_id = st.selectbox(
            "Select Patient ID",
            ids
        )

        patient = None

        for row in data:
            if row[0] == selected_id:
                patient = row
                break

        fullname = st.text_input(
            "Full Name",
            patient[1]
        )

        dob = st.date_input(
            "Date of Birth",
            value=date.fromisoformat(
                patient[2]
            ),
            min_value=date(1950, 1, 1),
            max_value=date.today()
        )

        email = st.text_input(
            "Email Address",
            patient[3]
        )

        glucose = st.number_input(
            "Glucose",
            value=float(patient[4]),
            min_value=0.0
        )

        haemoglobin = st.number_input(
            "Haemoglobin",
            value=float(patient[5]),
            min_value=0.0
        )

        cholesterol = st.number_input(
            "Cholesterol",
            value=float(patient[6]),
            min_value=0.0
        )

        if st.button(
            "Update Patient"
        ):

            prediction = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            update_patient(
                selected_id,
                fullname,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                prediction
            )

            st.success(
                "Patient Updated Successfully"
            )

            st.info(
                f"Updated Prediction: {prediction}"
            )

    else:
        st.warning(
            "No Records Found"
        )

# =====================================================
# DELETE RECORD
# =====================================================

elif menu == "Delete Record":

    st.subheader(
        "Delete Patient"
    )

    data = get_patients()

    if data:

        ids = [
            row[0]
            for row in data
        ]

        selected_id = st.selectbox(
            "Select Patient ID",
            ids
        )

        if st.button(
            "Delete"
        ):

            delete_patient(
                selected_id
            )

            st.success(
                "Record Deleted Successfully"
            )

    else:
        st.warning(
            "No Records Found"
        )

