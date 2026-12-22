
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Windows Registry Monitor",
    page_icon="🛡️",
    layout="wide"
)

# -------------------------------
# FILE CONFIGURATION
# -------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOG_FILE = DATA_DIR / "registry_logs.csv"

DATA_DIR.mkdir(exist_ok=True)

# -------------------------------
# DASHBOARD HEADER
# -------------------------------

st.title("🛡️ Windows Registry Monitoring System")

st.markdown(
    "Monitor Windows Registry changes and "
    "identify potentially suspicious modifications."
)

st.divider()

# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("🛡️ Security Monitor")

st.sidebar.info(
    "Windows Registry Change Detection Dashboard"
)

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.rerun()

st.sidebar.caption(
    "Cybersecurity Project | Python + Streamlit"
)

# -------------------------------
# LOAD REGISTRY LOGS
# -------------------------------

def load_logs():

    if not LOG_FILE.exists():
        return pd.DataFrame()

    try:
        df = pd.read_csv(LOG_FILE)

        if df.empty:
            return df

        return df

    except pd.errors.EmptyDataError:
        return pd.DataFrame()

    except Exception as error:
        st.error(f"Unable to read registry logs: {error}")
        return pd.DataFrame()


df = load_logs()

# -------------------------------
# SECURITY OVERVIEW
# -------------------------------

st.subheader("📊 Security Overview")

col1, col2, col3 = st.columns(3)

total_changes = len(df)

if total_changes > 0:
    latest_status = "Change Detected"
else:
    latest_status = "No Changes"

col1.metric(
    "Total Registry Changes",
    total_changes
)

col2.metric(
    "Latest Status",
    latest_status
)

col3.metric(
    "Monitoring Status",
    "Log Available" if LOG_FILE.exists() else "Waiting for Logs"
)

st.divider()

# -------------------------------
# REGISTRY CHANGE HISTORY
# -------------------------------

st.subheader("🔍 Registry Change History")

if not df.empty:

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # ---------------------------
    # CHANGE REPORT
    # ---------------------------

    st.subheader("📄 Download Change Report")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv_data,
        file_name="registry_change_report.csv",
        mime="text/csv"
    )

else:

    st.info(
        "No registry changes recorded yet. "
        "Waiting for monitoring logs."
    )

# -------------------------------
# PROJECT INFORMATION
# -------------------------------

st.divider()

st.subheader("ℹ️ Project Information")

st.markdown("""
This project is designed to monitor selected Windows Registry
locations and identify potentially suspicious modifications.

**Main objectives:**

1. Monitor Windows autorun registry keys.
2. Detect suspicious registry modifications.
3. Compare registry data with a saved baseline.
4. Display registry change alerts.
5. Generate downloadable registry change reports.
""")

# -------------------------------
# FOOTER
# -------------------------------

st.divider()

st.caption(
    "Windows Registry Monitoring System | "
    f"Last dashboard refresh: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)

st.caption(
    "Note: The cloud dashboard displays uploaded or received "
    "registry logs. Actual Windows registry scanning must run "
    "on a Windows computer."
)
