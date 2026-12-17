import streamlit as st
import pandas as pd
from pathlib import Path
from collector import validate_records, load_csv

st.set_page_config(page_title="Data Collection & Validation", layout="wide")
st.title("Intelligent Data Collection and Validation System")
st.caption("Portfolio simulation • Data intake • Validation • Deduplication • Provenance")

sample_path = Path(__file__).parent / "data" / "sample_submissions.csv"
st.sidebar.header("Choose input")
source = st.sidebar.radio("Data source", ["Sample records", "Upload CSV", "Enter a record"])
if source == "Sample records":
    raw = pd.read_csv(sample_path)
elif source == "Upload CSV":
    file = st.sidebar.file_uploader("Upload CSV", type=["csv"])
    raw = pd.read_csv(file) if file else pd.DataFrame(columns=["record_id","name","email","source","collected_at"])
else:
    with st.form("record_form"):
        rid = st.text_input("Record ID", "WEB-NEW-001")
        name = st.text_input("Name")
        email = st.text_input("Email")
        source_name = st.text_input("Collection source", "Manual form")
        collected = st.text_input("Collected at (ISO date)", "2026-12-17")
        add = st.form_submit_button("Add record")
    raw = pd.DataFrame([{"record_id":rid,"name":name,"email":email,"source":source_name,"collected_at":collected}]) if add else pd.read_csv(sample_path)

if len(raw):
    cleaned, issues, metrics = validate_records(raw)
    a,b,c,d = st.columns(4)
    a.metric("Records received", metrics["received"])
    b.metric("Valid", metrics["valid"])
    c.metric("Invalid", metrics["invalid"])
    d.metric("Duplicates", metrics["duplicates"])
    st.subheader("Validation results")
    st.dataframe(issues, use_container_width=True)
    st.subheader("Clean records")
    st.dataframe(cleaned, use_container_width=True)
    st.download_button("Download clean CSV", cleaned.to_csv(index=False), "clean_records.csv", "text/csv")
    st.download_button("Download validation issues", issues.to_csv(index=False), "validation_issues.csv", "text/csv")
else:
    st.info("Upload a CSV or choose the sample records to begin.")
