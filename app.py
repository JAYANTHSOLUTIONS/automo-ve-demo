import streamlit as st
import pandas as pd
import numpy as np
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Automo_ve | Hero x Mahindra AI",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS FOR "PRO" LOOK ---
st.markdown("""
    <style>
    .main { background-color: #0E1117; }
    .stMetric { background-color: #262730; padding: 10px; border-radius: 5px; border-left: 5px solid #FEEF4C; }
    h1, h2, h3 { color: #FAFAFA; font-family: 'Helvetica', sans-serif; }
    .stAlert { background-color: #ff4b4b20; border: 1px solid #ff4b4b; color: #ff4b4b; }
    .success-box { padding: 10px; background-color: #21c35420; border: 1px solid #21c354; border-radius: 5px; color: #21c354; }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE (LOGIN SIMULATION) ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# --- LOGIN SCREEN ---
if not st.session_state.logged_in:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.title("🔐 Automo_ve Enterprise")
        st.write("Secure Access for Service Network Managers")
        
        with st.form("login_form"):
            st.text_input("Enterprise ID", value="HERO-M&M-ADMIN")
            st.text_input("Password", type="password", value="********")
            submitted = st.form_submit_button("Authenticate System")
            
            if submitted:
                with st.spinner("Verifying Biometrics..."):
                    time.sleep(1.5) # Fake delay for realism
                st.session_state.logged_in = True
                st.rerun()
    st.stop()

# --- MAIN DASHBOARD (AFTER LOGIN) ---

# Sidebar
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/1/12/User_icon_2.svg/1024px-User_icon_2.svg.png", width=50)
    st.write("**Admin:** Raghav (Chief Engineer)")
    st.write("**Access Level:** Level 5 (Master Agent)")
    st.divider()
    scenario = st.radio("⚡ Simulation Controller", 
        ["Normal Operation", "Critical Failure (Overheat)", "UEBA Security Breach"])
    st.divider()
    st.info("System Version: v2.4.1 (Beta)")

# Header
st.title("🚗 Automo_ve: Predictive Service Orchestrator")
st.markdown("### Strategic Partnership: Hero MotoCorp 🤝 Mahindra & Mahindra")
st.markdown("---")

# Tabs for Organization
tab1, tab2, tab3 = st.tabs(["📊 Live Fleet Dashboard", "🧠 Agent Neural Net", "🛡️ Security & Logs"])

# --- TAB 1: FLEET DASHBOARD ---
with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📍 National Service Network Status")
        # Fake Map Data (India Cities)
        map_data = pd.DataFrame({
            'lat': [13.0827, 28.7041, 19.0760, 12.9716, 17.3850],
            'lon': [80.2707, 77.1025, 72.8777, 77.5946, 78.4867],
            'status': [10, 50, 20, 80, 30] # Size of bubble
        })
        st.map(map_data, zoom=4)
    
    with col2:
        st.subheader("📈 Fleet Health Metrics")
        if scenario == "Normal Operation":
            st.metric("Avg Fleet Temp", "88°C", "-2.1°C")
            st.metric("Service Queue", "12 Vehicles", "Low Load")
            st.success("All systems nominal.")
        else:
            st.metric("Avg Fleet Temp", "112°C", "+24°C", delta_color="inverse")
            st.metric("Service Queue", "CRITICAL LOAD", "High Priority")
            st.error("⚠️ ANOMALY DETECTED IN TN-07 REGION")

# --- TAB 2: AGENT ORCHESTRATION (THE STORY) ---
with tab2:
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("🩺 Diagnostic Agent Output")
        if scenario == "Critical Failure (Overheat)":
            st.markdown("""
            **Vehicle ID:** TN-07-HEX-2025  
            **Fault:** Engine Coolant Pump Failure  
            **Confidence:** 99.8%  
            **RCA Insight:** *Batch #404 recurring defect. Feedback loop sent to Manufacturing.*
            """)
            st.line_chart([100, 105, 110, 125, 130, 135])
        else:
            st.write("Listening to telemetry streams...")
            st.line_chart([90, 92, 91, 89, 90, 91])
            
    with c2:
        st.subheader("🗣️ Customer Engagement Agent")
        if scenario == "Critical Failure (Overheat)":
            st.markdown("### 📞 Live Transcript")
            st.text("Agent: Hello! Critical pump failure imminent.")
            st.text("User: Can I drive it?")
            st.text("Agent: No. Tow truck dispatched. Slot booked at Anna Nagar.")
            st.button("View Appointment Details", type="primary")
        else:
            st.info("Agent Idle. No active calls.")

# --- TAB 3: SECURITY (UEBA) ---
with tab3:
    st.subheader("🔒 User & Entity Behavior Analytics (UEBA)")
    
    if scenario == "UEBA Security Breach":
        st.error("🚨 SECURITY ALERT: UNAUTHORIZED API CALL")
        st.code("""
        TIMESTAMP: 2025-12-09 14:02:11
        ENTITY: Scheduling_Agent_v2
        ACTION: WRITE_ACCESS -> /firmware/brakes
        POLICY: DENIED (Role Mismatch)
        STATUS: BLOCKED BY MASTER AGENT
        """, language="bash")
    else:
        st.success("🛡️ UEBA Active: No Anomalies Detected")
        st.code("System Integrity: 100% | Monitoring 54 Active Agents", language="bash")

# Footer logic for download (The "Fake" actionable item)
st.sidebar.markdown("---")
csv = "Vehicle_ID,Status,Temp\nTN01,OK,90\nTN02,FAIL,120"
st.sidebar.download_button("📥 Download Fleet Report", csv, "report.csv", "text/csv")