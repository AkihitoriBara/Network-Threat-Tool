import streamlit as st
import re
import time

st.set_page_config(page_title="Network Threat Tool", page_icon="🛡️")

st.title("🛡️ Threat Identification Analyzer")
st.markdown("---")

# 1. Phishing URL Analyzer
st.header("1. Phishing URL Analyzer")
url = st.text_input("Enter URL to analyze:", "http://secure-login-update-account.com")

if st.button("Analyze URL"):
    st.info(f"Analyzing URL: {url}")
    suspicious_keywords = ['login', 'update', 'secure', 'account', 'verify', 'bank', 'paypal', 'admin']
    score = 0
    
    if not url.startswith("https"):
        st.warning("Warning: URL does not use HTTPS.")
        score += 2
    if len(url) > 60:
        st.warning("Warning: URL is suspiciously long.")
        score += 1
    
    for word in suspicious_keywords:
        if word in url.lower():
            st.warning(f"Warning: Found suspicious keyword '{word}'.")
            score += 1

    if score == 0:
        st.success("STATUS: URL looks relatively safe.")
    elif score <= 2:
        st.info("STATUS: URL is slightly suspicious.")
    else:
        st.error("STATUS: HIGH RISK! Likely a phishing attempt!")

st.markdown("---")

# 2. Password Vulnerability Check
st.header("2. Password Check")
pwd = st.text_input("Enter password to test:", type="password")

if st.button("Check Strength"):
    if len(pwd) < 8:
        st.error("Weak: Password is too short.")
    elif not re.search("[a-z]", pwd) or not re.search("[A-Z]", pwd) or not re.search("[0-9]", pwd):
        st.warning("Moderate: Lacks complexity (Mix caps/numbers).")
    elif not re.search("[_@$#%^&*!]", pwd):
        st.info("Good: Needs special characters for maximum safety.")
    else:
        st.success("Strong: Password is highly secure!")

st.markdown("---")

# 3. DDoS Simulation
st.header("3. DDoS Simulator (Conceptual)")
if st.button("Run Simulation"):
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for i in range(1, 26):
        status_text.text(f"Sending flood packet {i}/25...")
        progress_bar.progress(i * 4)
        time.sleep(0.1)
        if i == 10: st.toast("Server response time increasing...")
        if i == 24: st.toast("Target server crashed!", icon="🔥")
    
    st.success("Simulation Complete.")