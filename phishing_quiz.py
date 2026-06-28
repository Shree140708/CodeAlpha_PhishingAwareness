import streamlit as st

# Configure the web page layout
st.set_page_config(page_title="CyberSafe Training", page_icon="🛡️", layout="centered")

# App Header
st.title("🛡️ CyberSafe: Phishing Awareness Training")
st.write("Welcome! Test your skills to see if you can spot a social engineering attack.")
st.markdown("---")

# --- QUESTION 1 ---
st.subheader("Scenario 1: The Urgent Security Alert")
st.info("""
You receive an urgent email from **security@paypa1-support.com** stating: 
*'Your account will be permanently suspended within 24 hours due to suspicious activity. Click the link below to verify your identity immediately.'*
""")

q1 = st.radio(
    "What is your assessment of this email?",
    ["It is a legitimate security alert from PayPal.", "It is a Phishing Attack."],
    key="quiz_q1"
)

if st.button("Submit Answer 1"):
    if q1 == "It is a Phishing Attack.":
        st.success("🎯 **Correct!** Excellent eye. Look closely at the domain: 'paypa1' uses the number '1' instead of the letter 'l' (Typosquatting). Also, artificial urgency is a classic phishing indicator.")
    else:
        st.error("❌ **Incorrect.** This is a trick! Attackers use look-alike domains and high-pressure threats to force you into clicking links without thinking.")

st.markdown("---")

# --- QUESTION 2 ---
st.subheader("Scenario 2: Unexpected MFA Prompts")
st.info("""
Out of nowhere, your phone receives 10 consecutive push notifications asking you to approve a login to your student portal. A minute later, you get a text from an unknown number saying: 
*'This is IT Support. We are having a system glitch. Please accept one login prompt to clear the error.'*
""")

q2 = st.radio(
    "What should you do?",
    ["Approve the request just to make the notifications stop.", "Deny the requests and report it directly to your official university IT team."],
    key="quiz_q2"
)

if st.button("Submit Answer 2"):
    if q2 == "Deny the requests and report it directly to your official university IT team.":
        st.success("🎯 **Correct!** This is a sophisticated social engineering method known as an **MFA Fatigue (Prompt Bombing)** attack. The attacker already has your password and is trying to annoy or trick you into hitting 'Approve'.")
    else:
        st.error("❌ **Incorrect.** Never approve unexpected security prompts! Granting access lets the attacker straight into your account.")