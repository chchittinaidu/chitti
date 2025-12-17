import streamlit as st
import csv
import os
from datetime import date

CSV_FILE = "students.csv"

st.title("Student Admission Form")

with st.form("admission_form"):
    student_name = st.text_input("Student Name")
    admission_date = st.date_input("Admission Date", value=date.today())
    father_name = st.text_input("Father Name")
    mother_name = st.text_input("Mother Name")
    mobile_number = st.text_input("Mobile Number")
    dob = st.date_input("Date of Birth")
    aadhaar_number = st.text_input("Aadhaar Number")

    submitted = st.form_submit_button("Submit")

if submitted:
    errors = []
    if not student_name.strip():
        errors.append("Student Name is required.")
    if mobile_number and not mobile_number.isdigit():
        errors.append("Mobile Number must contain digits only.")
    if aadhaar_number and not aadhaar_number.isdigit():
        errors.append("Aadhaar Number must contain digits only.")

    if errors:
        for e in errors:
            st.error(e)
    else:
        header = [
            "Student Name",
            "Admission Date",
            "Father Name",
            "Mother Name",
            "Mobile Number",
            "Date of Birth",
            "Aadhaar Number",
        ]

        row = [
            student_name,
            admission_date.isoformat(),
            father_name,
            mother_name,
            mobile_number,
            dob.isoformat(),
            aadhaar_number,
        ]

        file_exists = os.path.exists(CSV_FILE)
        try:
            with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow(header)
                writer.writerow(row)
            st.success(f"Saved admission for {student_name} to {CSV_FILE}.")
        except Exception as ex:
            st.error(f"Failed to save data: {ex}")

        # Optionally show saved row
        st.write(row)
