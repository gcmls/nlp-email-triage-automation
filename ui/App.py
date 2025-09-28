import streamlit as st
import requests, os

st.set_page_config(page_title="Email Triage", layout="wide")
st.title("📬 NLP Email Triage")

api_url = os.environ.get("API_URL", "http://localhost:8000")

col1, col2 = st.columns(2)
with col1:
    subject = st.text_input("Subject", value="Invoice question INV-1002")
with col2:
    sender = st.text_input("Sender (optional)", value="customer@example.com")

body = st.text_area("Body", height=200, value="Hi team, what is the due date for INV-1002?")
if st.button("Run triage"):
    try:
        r = requests.post(f"{api_url}/triage", json={"subject": subject, "body": body, "sender": sender}, timeout=15)
        r.raise_for_status()
        data = r.json()
        st.success(f"Intent: **{data.get('intent')}**")
        st.subheader("Entities")
        st.json(data.get("entities", {}))
        st.subheader("Suggested reply")
        st.info(data.get("reply_suggestion"))
    except Exception as e:
        st.error(f"Request failed: {e}")
