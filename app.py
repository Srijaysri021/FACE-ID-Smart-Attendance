import streamlit as st
import pandas as pd
import subprocess
import sys
from datetime import datetime
from database import create_database, get_attendance

st.set_page_config(
    page_title="FACE ID",
    page_icon="👤",
    layout="wide"
)

create_database()

st.title("👤 FACE ID")
st.subheader("Smart Attendance System")

st.sidebar.title("FACE ID")
st.sidebar.caption("AI Attendance Dashboard")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Face Recognition", "Attendance Reports"]
)

records = get_attendance()

df = pd.DataFrame(
    records,
    columns=[
        "Record ID", "User ID", "Name",
        "Date", "Time", "Status"
    ]
)

today = datetime.now().strftime("%Y-%m-%d")

if menu == "Dashboard":

    st.header("Attendance Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))

    col2.metric(
        "Present Today",
        df[df["Date"] == today]["User ID"].nunique()
    )

    col3.metric(
        "Recorded Users",
        df["User ID"].nunique()
    )

    st.divider()

    st.subheader("Attendance Analytics")

    if not df.empty:
        chart = df.groupby("Date").size()
        st.bar_chart(chart)
    else:
        st.info("No attendance records available.")

    st.subheader("Recent Attendance")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

elif menu == "Face Recognition":

    st.header("Live Face Recognition")

    st.info("Look at your webcam to mark attendance.")

    if st.button(
        "Start Face Recognition",
        type="primary"
    ):

        subprocess.Popen(
            [sys.executable, "recognize.py"]
        )

        st.success("Camera started. Press Q to close.")

    if st.button("Refresh Attendance"):
        st.rerun()

elif menu == "Attendance Reports":

    st.header("Attendance Reports")

    search = st.text_input("Search by Name")

    filtered = df[
        df["Name"].str.contains(
            search,
            case=False,
            regex=False,
            na=False
        )
    ] if not df.empty else df

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download Attendance CSV",
        data=filtered.to_csv(index=False),
        file_name="attendance_report.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "Developed by Sridhar | Python | OpenCV | Streamlit"
)