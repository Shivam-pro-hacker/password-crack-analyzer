# app.py

import streamlit as st
from analyzer.analyzer import analyze

# Page config
st.set_page_config(page_title="Password Analyzer", layout="centered")

# 🔥 Hacker-style CSS
st.markdown("""
<style>
body {
    background-color: #0d0d0d;
}
h1, h2, h3, h4, h5, h6, p, div {
    color: #00ff9f !important;
    font-family: 'Courier New', monospace;
}
.stTextInput input {
    background-color: #000000;
    color: #00ff9f;
    border: 1px solid #00ff9f;
}
.stButton button {
    background-color: #000000;
    color: #00ff9f;
    border: 1px solid #00ff9f;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("💀 PASSWORD CRACK ANALYZER")

# Input
password = st.text_input("Enter Target Password", type="password")

# Button
if st.button("INITIATE ANALYSIS"):
    if password:
        result = analyze(password)

        st.markdown("### ⚡ ANALYSIS REPORT")

        # 🔥 Strength meter
        score = result['score']
        st.progress(score / 100)

        if score < 30:
            st.error("STATUS: WEAK ❌")
        elif score < 70:
            st.warning("STATUS: MODERATE ⚠️")
        else:
            st.success("STATUS: STRONG ✅")

        # 🔥 Attack Simulation (FIXED)
        attack = result['crack_time']

        st.markdown("### 💻 ATTACK SIMULATION")

        st.code(f"""
[Dictionary Attack]  → {attack['dictionary']}
[Hybrid Attack]      → {attack['hybrid']}
[Brute Force]        → {attack['bruteforce']}
""", language="bash")

        # 🔥 Highlight most vulnerable path
        st.markdown("### ⚠️ MOST LIKELY ATTACK VECTOR")

        if attack['dictionary'] == "Instant":
            st.error("Dictionary Attack (Immediate compromise)")
        elif "Seconds" in attack['hybrid'] or "Minutes" in attack['hybrid']:
            st.warning("Hybrid Attack (Fast cracking expected)")
        else:
            st.success("Brute-force required (Strong password)")

        # 🔥 Patterns
        st.markdown("### 🧠 DETECTED WEAKNESSES")

        if result["patterns"]:
            for p in result["patterns"]:
                st.markdown(f"- ⚠️ {p}")
        else:
            st.markdown("✔️ No obvious patterns detected")

        st.markdown("---")
        st.markdown("🔐 *System Analysis Complete*")

    else:
        st.warning("⚠️ ENTER PASSWORD TO PROCEED")