import streamlit as st
from database import *
from predictor import *
from datetime import date
import pandas as pd

st.set_page_config(
    page_title="Health Prediction System",
    layout="wide"
)

create_table()

# =========================
# TITLE
# =========================

st.markdown("""
<h1 style='text-align:center;color:#0E7490;'>
AI Health Prediction System
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<p style='text-align:center;font-size:18px;'>
Patient Health Management & Risk Prediction Platform
</p>
""", unsafe_allow_html=True)

st.divider()

# =========================
# SIDEBAR
# =========================

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Add Patient",
        "View Patients",
        "Update Patient",
        "Delete Patient"
    ]
)

# =========================
# DASHBOARD
# =========================

if menu == "Dashboard":

    st.header("Dashboard")

    data = view_patients()

    total = len(data)

    healthy = 0
    diabetes = 0
    heart = 0
    anemia = 0

    for row in data:

        remark = row[7]

        if remark == "Healthy":
            healthy += 1

        elif remark == "High Diabetes Risk":
            diabetes += 1

        elif remark == "High Heart Disease Risk":
            heart += 1

        elif remark == "Possible Anemia":
            anemia += 1

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Patients", total)
    col2.metric("Healthy", healthy)
    col3.metric("Diabetes Risk", diabetes)
    col4.metric("Heart Risk", heart)
    col5.metric("Anemia", anemia)

    st.divider()

    chart_data = pd.DataFrame(
        {
            "Count": [
                healthy,
                diabetes,
                heart,
                anemia
            ]
        },
        index=[
            "Healthy",
            "Diabetes",
            "Heart Risk",
            "Anemia"
        ]
    )

    st.subheader("Health Risk Overview")
    st.bar_chart(chart_data)

    st.divider()

    st.subheader("Recent Patients")

    if total > 0:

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
            df.tail(10),
            use_container_width=True
        )

        csv = df.to_csv(index=False)

        st.download_button(
            label="Download Patient Report",
            data=csv,
            file_name="patients_report.csv",
            mime="text/csv"
        )

    else:
        st.info("No Patients Available")

# =========================
# ADD PATIENT
# =========================

elif menu == "Add Patient":

    st.header("Add Patient")

    col1, col2 = st.columns(2)

    with col1:

        full_name = st.text_input(
            "Full Name"
        )

        dob = st.date_input(
            "Date Of Birth",
            max_value=date.today()
        )

        email = st.text_input(
            "Email Address"
        )

    with col2:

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

        if full_name.strip() == "":
            st.error("Please Enter Name")

        elif email.strip() == "":
            st.error("Please Enter Email")

        elif "@" not in email:
            st.error("Invalid Email")

        else:

            remarks = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            add_patient(
                full_name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )

            st.success(
                "Patient Added Successfully"
            )

            if remarks == "Healthy":
                st.success(remarks)

            elif remarks == "Possible Anemia":
                st.warning(remarks)

            else:
                st.error(remarks)

# =========================
# VIEW PATIENTS
# =========================

elif menu == "View Patients":

    st.header("View Patients")

    data = view_patients()

    search = st.text_input(
        "Search Patient Name"
    )

    if len(data) > 0:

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

        if search:

            df = df[
                df["Name"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.write(
            "Total Records Found:",
            len(df)
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    else:

        st.warning(
            "No Patients Found"
        )

# =========================
# UPDATE PATIENT
# =========================

elif menu == "Update Patient":

    st.header("Update Patient")

    data = view_patients()

    if len(data) > 0:

        patient_ids = []

        for row in data:
            patient_ids.append(row[0])

        selected_id = st.selectbox(
            "Select Patient ID",
            patient_ids
        )

        patient = None

        for row in data:

            if row[0] == selected_id:
                patient = row
                break

        if patient:

            full_name = st.text_input(
                "Full Name",
                value=patient[1]
            )

            email = st.text_input(
                "Email",
                value=patient[3]
            )

            glucose = st.number_input(
                "Glucose",
                value=float(patient[4])
            )

            haemoglobin = st.number_input(
                "Haemoglobin",
                value=float(patient[5])
            )

            cholesterol = st.number_input(
                "Cholesterol",
                value=float(patient[6])
            )

            if st.button("Update Patient"):

                remarks = predict_health(
                    glucose,
                    haemoglobin,
                    cholesterol
                )

                update_patient(
                    selected_id,
                    full_name,
                    patient[2],
                    email,
                    glucose,
                    haemoglobin,
                    cholesterol,
                    remarks
                )

                st.success(
                    "Patient Updated Successfully"
                )

                st.rerun()

    else:

        st.warning(
            "No Patients Found"
        )

# =========================
# DELETE PATIENT
# =========================

elif menu == "Delete Patient":

    st.header("Delete Patient")

    st.warning(
        "This action cannot be undone."
    )

    data = view_patients()

    if len(data) > 0:

        patient_ids = []

        for row in data:
            patient_ids.append(row[0])

        selected_id = st.selectbox(
            "Select Patient ID",
            patient_ids
        )

        if st.button("Delete Patient"):

            delete_patient(
                selected_id
            )

            st.success(
                "Patient Deleted Successfully"
            )

            st.rerun()

    else:

        st.warning(
            "No Patients Found"
        )

# =========================
# FOOTER
# =========================

st.divider()

st.caption(
    "AI Health Prediction System | Developed using Python, Streamlit and SQLite"
)