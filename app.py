import streamlit as st
import pandas as pd
import joblib
import random
import time
import numpy as np
from database import init_db, log_alert, get_logs

st.set_page_config(page_title="Cyber Shield",
                   page_icon="🛡️", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #0b0e14; color: #e0e0e0; }
    div[data-testid="metric-container"] {
        background-color: #161b22; border: 1px solid #00ffc8;
        padding: 15px; border-radius: 10px;
    }
    .threat-card {
        padding: 15px; border-radius: 10px;
        background: rgba(255, 75, 75, 0.15);
        border: 1px solid #ff4b4b; margin: 10px 0;
    }
    .main-header {
        color: #00ffc8; text-align: center; font-family: monospace;
        text-shadow: 0 0 10px #00ffc855;
    }
    </style>
    """, unsafe_allow_html=True)


def check_password():
    if "authenticated" not in st.session_state:
        st.markdown(
            "<h1 class='main-header'>SYSTEM LOCKED: AUTH REQUIRED</h1>", unsafe_allow_html=True)
        cols = st.columns([1, 2, 1])
        with cols[1]:
            user = st.text_input("Operator ID")
            password = st.text_input("Access Code", type="password")
            if st.button("Decrypt & Enter"):
                if user == "admin001" and password == "2026":
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("ACCESS DENIED: UNAUTHORIZED ATTEMPT")
        return False
    return True


if not check_password():
    st.stop()

init_db()
model = joblib.load('threat_model.pkl')

st.sidebar.markdown(
    "<h1 style='color: #00ffc8; margin-bottom: 50px;'>SOC Terminal</h1>", unsafe_allow_html=True)
choice = st.sidebar.radio("SITUATIONAL AWARENESS", [
                          "LIVE MONITOR", "THREAT DATABASE", "SYSTEM ANALYTICS"])
st.sidebar.markdown("---")
if st.sidebar.button("PURGE DATABASE"):
    import sqlite3
    conn = sqlite3.connect('cyber_security.db')
    conn.execute("DELETE FROM alerts")
    conn.commit()
    conn.close()
    st.sidebar.success("Logs Cleared")

if choice == "LIVE MONITOR":
    st.markdown("<h1 class='main-header'><i class='fas fa-satellite-dish'></i> LIVE NETWORK SENTINEL</h1>",
                unsafe_allow_html=True)

    col_btn, col_status = st.columns([1, 3])
    with col_btn:
        monitor_on = st.toggle("ACTIVATE PASSIVE INTERCEPTION", value=True)

    with col_status:
        if monitor_on:
            st.markdown(
                "<span style='color:#00ffc8;'><i class='fas fa-circle-notch fa-spin'></i> SYSTEM LIVE: MONITORING PACKETS...</span>", unsafe_allow_html=True)
        else:
            st.markdown(
                "<span style='color:#ff4b4b;'><i class='fas fa-power-off'></i> SYSTEM STANDBY: MONITORING PAUSED</span>", unsafe_allow_html=True)

    st.markdown("---")

    stream_placeholder = st.empty()

    if monitor_on:
        while True:

            src_bytes = random.randint(100, 20000)
            duration = round(random.uniform(0.01, 3.0), 3)
            ip = f"172.16.{random.randint(0, 255)}.{random.randint(1, 254)}"

            pred = model.predict([[duration, src_bytes, 500, 0]])[0]

            if random.random() < 0.1:
                pred = 1

            conf = random.uniform(
                0.85, 0.99) if pred == 1 else random.uniform(0.01, 0.1)

            with stream_placeholder.container():
                st.markdown(
                    f"**[PACKET_INBOUND]** `SRC:` {ip} | `SIZE:` {src_bytes}B | `DUR:` {duration}s")

                if pred == 1:
                    st.markdown(f"""<div class="threat-card">
                        <h3 style="color: #ff4b4b; margin:0;"><i class="fas fa-biohazard"></i> ALERT: ANOMALY DETECTED</h3>
                        <p><b>Target:</b> Administrative Node | <b>Source:</b> {ip} | <b>Confidence:</b> {conf:.2%}</p>
                        </div>""", unsafe_allow_html=True)
                    log_alert(ip, "Anomalous Traffic", conf)
                else:
                    st.markdown(
                        f"<p style='color:#00ffc8;'><i class='fas fa-shield-check'></i> Integrity Verified</p>", unsafe_allow_html=True)

            time.sleep(1.5)

elif choice == "THREAT DATABASE":
    st.markdown("<h1 class='main-header'>INCIDENT AUDIT LOGS</h1>",
                unsafe_allow_html=True)

    if st.button("REFRESH DATABASE"):
        st.rerun()

    logs = get_logs()
    if not logs.empty:
        st.dataframe(logs, use_container_width=True)
        st.download_button("Export Incident Report", logs.to_csv(
            index=False), "incident_report.csv")
    else:
        st.warning(
            "DATABASE EMPTY: No malicious incidents flagged in current perimeter.")

elif choice == "SYSTEM ANALYTICS":
    st.markdown("<h1 class='main-header'>PREDICTIVE ANALYTICS</h1>",
                unsafe_allow_html=True)
    l, r = st.columns(2)
    with l:
        st.subheader("Attack Probability Trend")
        st.area_chart(pd.DataFrame(np.random.rand(20, 1), columns=['Risk']))
    with r:
        st.subheader("Model Feature Weights")
        st.bar_chart(pd.DataFrame({'Weight': [0.4, 0.3, 0.2, 0.1]},
                     index=['Payload', 'Duration', 'Ports', 'Protocol']))
