import streamlit as st
from pypdf import PdfReader
import io
import re
import pandas as pd

st.set_page_config(page_title="Pharma QA Reviewer", layout="wide")

# --- Sidebar ---
with st.sidebar:
    st.header("Settings")
    st.write("Select the fields to validate:")
    check_batch = st.checkbox("Batch Number", value=True)
    check_date = st.checkbox("Date", value=True)
    check_signature = st.checkbox("Signature", value=True)

# --- Main Area ---
st.title("Pharma Document Reviewer")
st.write("Upload a BMR/BPR document to scan for missing fields.")

# Accept both PDF and TXT for testing
uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt"])

if uploaded_file is not None:
    text = ""
    
    # Read the file based on its type
    if uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(uploaded_file.read()))
        for page in reader.pages:
            text += page.extract_text() + "\n"
    else:
        text = uploaded_file.read().decode("utf-8")
    
    st.subheader("Review Results")
    
    anomalies = []

    # 1. Check for Batch Number
    if check_batch:
        if re.search(r"batch[\s\-:]*[a-zA-Z0-9]+", text, re.IGNORECASE):
            st.success("✅ Valid Batch Number format found.")
        else:
            st.error("❌ Anomaly: Batch Number is MISSING or invalid.")
            anomalies.append("Batch Number")

    # 2. Check for Date
    if check_date:
        if re.search(r"\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4}", text):
            st.success("✅ Date format found.")
        else:
            st.error("❌ Anomaly: Date is MISSING or invalid format.")
            anomalies.append("Date")

    # 3. Check for Signature
    if check_signature:
        if re.search(r"sign", text, re.IGNORECASE):
            st.success("✅ Signature block found.")
        else:
            st.error("❌ Anomaly: Signature is MISSING.")
            anomalies.append("Signature")

    st.divider()
    if len(anomalies) > 0:
        st.warning(f"Action Required: {len(anomalies)} anomalies found.")
    else:
        st.success("Document looks complete.")
        # --- NEW: Summary Table ---
    st.divider()
    st.subheader("Audit Summary")
    
    # Create a simple table
    summary_data = {
        "Field": ["Batch Number", "Date", "Signature"],
        "Status": [
            "❌ Missing" if "Batch Number" in anomalies else "✅ Pass",
            "❌ Missing" if "Date" in anomalies else "✅ Pass",
            "❌ Missing" if "Signature" in anomalies else "✅ Pass"
        ]
    }
    
    df = pd.DataFrame(summary_data)
    st.table(df)