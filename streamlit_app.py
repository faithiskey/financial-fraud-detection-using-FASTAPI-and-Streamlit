import streamlit as st
import pandas as pd
import requests
import json
import plotly.express as px

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="FinGuard AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------
# CUSTOM STYLE (Stripe-like feel)
# ---------------------------
st.markdown("""
<style>
    .main {
        background-color: #0f172a;
        color: white;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        color: white;
    }

    .stMetric {
        background-color: #111827;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.3);
    }

    .stDataFrame {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------
# SIDEBAR NAVIGATION
# ---------------------------
st.sidebar.title("💳 FinGuard AI")
page = st.sidebar.radio("Navigation", ["Dashboard", "Upload Transactions", "Reports"])

API_URL = "http://127.0.0.1:8000/upload-financial-records"

# ---------------------------
# DASHBOARD PAGE
# ---------------------------
if page == "Dashboard":

    st.title("📊 Fraud Intelligence Dashboard")
    st.write("Real-time overview of financial fraud detection system")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Transactions", "12,450")
    col2.metric("Fraud Cases", "312", "+4%")
    col3.metric("Anomalies", "198", "-2%")
    col4.metric("Risk Score", "Medium")

    # Fake demo data (replace with API later)
    df_demo = pd.DataFrame({
        "Type": ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"],
        "Count": [3000, 4200, 2500, 800, 1950]
    })

    fig = px.pie(df_demo, names="Type", values="Count", title="Transaction Distribution")
    st.plotly_chart(fig, use_container_width=True)

    st.info("Upload real financial data in the Upload tab to generate live insights.")


# ---------------------------
# UPLOAD PAGE
# ---------------------------
elif page == "Upload Transactions":

    st.title("📤 Upload Financial Records")

    uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

    if uploaded_file:

        df = pd.read_csv(uploaded_file)
        st.subheader("Preview Data")
        st.dataframe(df.head())

        if st.button("Run AI Fraud Detection 🚀"):

            with st.spinner("Analyzing transactions..."):

                response = requests.post(
                    API_URL,
                    files={"file": uploaded_file}
                )

            if response.status_code == 200:

                result = response.json()["report"]

                st.success("Analysis Complete")

                # ---------------------------
                # KPI CARDS
                # ---------------------------
                col1, col2, col3 = st.columns(3)

                col1.metric("Total Records", result["total_records"])
                col2.metric("Fraud Cases", result["fraud_cases"])
                col3.metric("Anomalies", result["anomaly_cases"])

                # ---------------------------
                # STATUS
                # ---------------------------
                if result["status"] == "NO FRAUD DETECTED":
                    st.success("🟢 No Fraud Detected")
                else:
                    st.error("🔴 Fraud Detected")

                # ---------------------------
                # DOWNLOAD REPORT
                # ---------------------------
                st.download_button(
                    "Download Fraud Report",
                    data=json.dumps(result, indent=4),
                    file_name="fraud_report.json",
                    mime="application/json"
                )

            else:
                st.error("API error. Ensure FastAPI is running.")


# ---------------------------
# REPORTS PAGE
# ---------------------------
elif page == "Reports":

    st.title("📄 Fraud Reports")

    st.info("This section will store historical fraud reports (can be connected to database).")

    st.warning("Upgrade idea: connect this to Postgres or Snowflake for real SaaS storage.")