# 🏦 AI-Integrated Digital Banking Security System (DLD + ML)

A hybrid two-layer banking security prototype combining **Python Machine Learning (Isolation Forest)** for behavioral fraud detection with a **Logisim-evolution Digital Logic Circuit** for hardware-level transaction authorization.

## ⚙️ How It Works
1. **Python AI Engine (`bank_ai_security.py`):** Evaluates PIN, balance, transaction amount, hour, and automatic 1-hour transaction velocity to generate a 4-bit binary control bus (`P, B, A, O`) and trigger dynamic Step-Up 2FA OTP verification when high risk is detected.
2. **DLD Logic Circuit (`BANKING_AI_SECURITY.circ`):** Uses `NOT`, `AND`, and `OR` gates along with a `2 Hz` clock to control a **Green LED** (Approved), **Yellow LED** (OTP Required), and **Blinking Red LED + Buzzer** (Fraud Alarm).

## 🚀 How to Run
- **Web Dashboard:** Double-click `START_APP.bat` or run `python -m streamlit run bank_ai_security.py`
- **DLD Circuit:** Open `BANKING_AI_SECURITY.circ` in **Logisim-evolution** and switch to **Simulate** mode.
