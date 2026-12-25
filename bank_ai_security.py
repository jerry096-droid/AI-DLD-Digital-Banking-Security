import streamlit as st
import numpy as np
from sklearn.ensemble import IsolationForest
import random
import time

st.set_page_config(page_title="AI + DLD Banking Security", page_icon="🏦", layout="centered")

# --- 1. Train Lightweight AI Anomaly Model (Isolation Forest) ---
@st.cache_resource
def load_ai_model():
    np.random.seed(42)
    normal_amounts = np.random.uniform(500, 25000, 200)
    normal_hours = np.random.randint(8, 22, 200)
    normal_velocity = np.random.randint(1, 3, 200)
    X_train = np.column_stack((normal_amounts, normal_hours, normal_velocity))

    model = IsolationForest(contamination=0.08, random_state=42)
    model.fit(X_train)
    return model

ai_model = load_ai_model()

# --- 2. Session State (Auto Velocity Tracking Included) ---
if "balance" not in st.session_state:
    st.session_state.balance = 100000
if "generated_otp" not in st.session_state:
    st.session_state.generated_otp = str(random.randint(1000, 9999))
if "failed_attempts" not in st.session_state:
    st.session_state.failed_attempts = 0
if "otp_required" not in st.session_state:
    st.session_state.otp_required = False
if "pending_tx" not in st.session_state:
    st.session_state.pending_tx = {}
if "tx_timestamps" not in st.session_state:
    st.session_state.tx_timestamps = []

CORRECT_PIN = "1234"

# Count how many transactions happened in the last 60 minutes (3600 seconds)
now = time.time()
st.session_state.tx_timestamps = [t for t in st.session_state.tx_timestamps if now - t <= 3600]
current_velocity = len(st.session_state.tx_timestamps) + 1

st.title("🏦 AI + DLD Digital Banking Security System")
st.caption("Hybrid Machine Learning Fraud Detection + Digital Logic Gate Verification")

col1, col2, col3 = st.columns(3)
col1.metric("Account Balance (PKR)", f"{st.session_state.balance:,}")
col2.metric("Failed PIN Counter (2-Bit)", f"{st.session_state.failed_attempts} / 3")
col3.metric("Auto Velocity (Last 1 Hr)", f"{len(st.session_state.tx_timestamps)} Tx")

if st.session_state.failed_attempts >= 3:
    st.error("🚨 ACCOUNT LOCKED (Counter = 11₂). Restart app to reset.")
    st.stop()

st.divider()

# --- 3. Clean Transaction Input Form (Auto Velocity - No Manual Slider!) ---
with st.form("tx_form"):
    st.subheader("Enter Transaction Details")
    pin_input = st.text_input("Enter 4-Digit PIN (Correct: 1234)", type="password")
    amount = st.number_input("Transfer Amount (PKR)", min_value=100, max_value=1000000, value=5000, step=500)
    hour = st.slider("Transaction Hour (0-23, e.g., 3 = 3:00 AM)", 0, 23, 14)
    submitted = st.form_submit_button("Analyze & Generate DLD Logic Signals")

def show_dld_results(P, B, A, O, risk_percent, vel):
    Y1 = int(P and B and (O or (not A)))
    Y2 = int(P and B and A and (not O))
    Y3 = int((not P) or (A and (not O)))

    st.divider()
    st.subheader("1️⃣ AI Risk Assessment")
    if A == 1:
        st.warning(f"⚠️ **AI Fraud Flag (A = 1)** — Anomaly Risk Score: **{risk_percent}%** (Auto-Detected Velocity: **{vel} tx/hr**)")
    else:
        st.success(f"✅ **AI Normal Transaction (A = 0)** — Anomaly Risk Score: **{risk_percent}%** (Auto-Detected Velocity: **{vel} tx/hr**)")

    st.subheader("2️⃣ Logisim 4-Bit Input Bus (Set These Pins in Logisim)")
    b1, b2, b3, b4 = st.columns(4)
    b1.metric("P (PIN Valid)", P)
    b2.metric("B (Balance OK)", B)
    b3.metric("A (AI Flag)", A)
    b4.metric("O (OTP Valid)", O)

    st.subheader("3️⃣ DLD Gate Outputs (Expected LEDs in Logisim)")
    o1, o2, o3 = st.columns(3)
    o1.metric("Y1: APPROVE (Green)", Y1)
    o2.metric("Y2: OTP_REQ (Yellow)", Y2)
    o3.metric("Y3: ALARM (Red)", Y3)
    return Y1, Y2, Y3

# --- 4. First Step: Initial Analysis ---
if submitted:
    P = 1 if pin_input == CORRECT_PIN else 0
    B = 1 if amount <= st.session_state.balance else 0
    O = 0

    features = np.array([[amount, hour, current_velocity]])
    pred = ai_model.predict(features)[0]
    raw_score = ai_model.decision_function(features)[0]
    risk_percent = int(np.clip((0.2 - raw_score) * 200, 5, 99))
    A = 1 if (pred == -1 or amount > 50000 or current_velocity >= 4) else 0

    if P == 0:
        st.session_state.failed_attempts += 1
        st.session_state.otp_required = False
        show_dld_results(P, B, A, O, risk_percent, current_velocity)
        st.error("🚨 SECURITY ALARM TRIGGERED! Invalid PIN entered (P = 0).")
    elif B == 0:
        st.session_state.otp_required = False
        show_dld_results(P, B, A, O, risk_percent, current_velocity)
        st.error("❌ TRANSACTION DECLINED: Insufficient Account Balance (B = 0).")
    elif A == 1:
        st.session_state.generated_otp = str(random.randint(1000, 9999))
        st.session_state.otp_required = True
        st.session_state.pending_tx = {"amount": amount, "risk": risk_percent, "vel": current_velocity}
        show_dld_results(P, B, A, O, risk_percent, current_velocity)
        st.warning("🔐 STEP-UP SECURITY: High risk detected! Please complete OTP verification below.")
    else:
        st.session_state.otp_required = False
        st.session_state.tx_timestamps.append(time.time())
        show_dld_results(P, B, A, O, risk_percent, current_velocity)
        st.session_state.balance -= amount
        st.success(f"🎉 TRANSACTION APPROVED! PKR {amount:,} transferred. New Balance: PKR {st.session_state.balance:,}")

# --- 5. Second Step: Dynamic OTP Section ---
if st.session_state.otp_required:
    st.divider()
    st.subheader("📱 Step-Up 2FA OTP Verification")
    st.info(f"Simulated SMS OTP sent to registered number: **{st.session_state.generated_otp}**")
    
    with st.form("otp_form"):
        otp_input = st.text_input("Enter 4-Digit SMS OTP")
        verify_btn = st.form_submit_button("Verify OTP & Authorize Transaction")

    if verify_btn:
        amt = st.session_state.pending_tx["amount"]
        risk = st.session_state.pending_tx["risk"]
        vel = st.session_state.pending_tx["vel"]
        if otp_input == st.session_state.generated_otp:
            st.session_state.tx_timestamps.append(time.time())
            show_dld_results(1, 1, 1, 1, risk, vel)
            st.session_state.balance -= amt
            st.session_state.otp_required = False
            st.success(f"🎉 OTP VERIFIED! PKR {amt:,} transferred. New Balance: PKR {st.session_state.balance:,}")
        else:
            show_dld_results(1, 1, 1, 0, risk, vel)
            st.error("🚨 INVALID OTP! Security Alarm remains active (O = 0, Y3 = 1).")
