import streamlit as st
import requests

st.set_page_config(page_title="Student Feedback Sentiment Analysis")

st.title("🎓 Student Feedback Sentiment Analysis")

feedback = st.text_area("Enter student feedback")

if st.button("Analyze Sentiment"):
    if feedback.strip():
        try:
            response = requests.post(
                "http://127.0.0.1:8000/predict",
                json={"feedback": feedback}
            )

            if response.status_code == 200:
                result = response.json()
                st.success(f"Sentiment: {result['sentiment']}")
            else:
                st.error("API Error")

        except Exception as e:
            st.error("Backend not running. Start FastAPI first.")

    else:
        st.warning("Please enter feedback text")