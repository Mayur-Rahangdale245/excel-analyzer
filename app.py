import streamlit as st
import pandas as pd
from io import BytesIO

# ---------------- TITLE ----------------
st.title("📊 Excel Data Cleaner & Analyzer")

# ---------------- INSTRUCTIONS ----------------
st.markdown("""
### 📌 How to Use This Tool:
1. Upload your Excel file  
2. Select the column you want to analyze  
3. View cleaned data and summary  
4. Download the processed file  

👉 Make sure your file contains numeric data (like Sales, Revenue, Amount).
""")

st.divider()

# ---------------- FILE UPLOAD ----------------
uploaded_file = st.file_uploader("📂 Upload your Excel file", type=["xlsx"])

# ---------------- MAIN LOGIC ----------------
if uploaded_file is not None:

    st.success("✅ File uploaded successfully!")

    # Read file
    df = pd.read_excel(uploaded_file)

    # ---------------- PREVIEW ----------------
    st.subheader("👀 Data Preview")
    st.dataframe(df.head())

    # Remove empty rows
    df = df.dropna(how="all")

    # ---------------- COLUMN SELECTION ----------------
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()

    if not numeric_cols:
        st.error("❌ No numeric columns found in your file.")
        st.stop()

    st.info("ℹ️ Select a column like Sales, Revenue, Amount etc.")

    selected_column = st.selectbox(
        "📊 Select column for analysis",
        numeric_cols
    )

    st.write("Available numeric columns:", numeric_cols)

    # Fill missing values
    df[selected_column] = df[selected_column].fillna(0)

    st.divider()

    # ---------------- CLEANED DATA ----------------
    st.subheader("🧹 Cleaned Data")
    st.dataframe(df)

    # ---------------- SUMMARY ----------------
    total = df[selected_column].sum()
    avg = df[selected_column].mean()

    st.subheader("📈 Analysis Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total", total)
    col2.metric("Average", avg)
    col3.metric("Records", len(df))

    st.divider()

    # ---------------- DOWNLOAD ----------------
    st.subheader("⬇️ Download Processed File")

    df["Total"] = total

    output = BytesIO()
    df.to_excel(output, index=False)

    st.download_button(
        label="📥 Download Cleaned File",
        data=output.getvalue(),
        file_name="cleaned_data.xlsx"
    )