import os
import streamlit as st
from google import genai

st.set_page_config(
    page_title="AI Doubt-Solving Agent",
    page_icon="🎓"
)

st.title("🎓 AI Doubt-Solving Agent")
st.write(
    "Ask your study doubts in English, Hindi or Hinglish "
    "and get a simple explanation."
)

branch = st.selectbox(
    "Select Your Branch",
    [
        "Computer Science & Engineering",
        "Mechanical Engineering",
        "Civil Engineering",
        "Electrical Engineering",
        "Electronics & Telecommunication",
        "Other"
    ]
)

subject = st.text_input(
    "Enter Subject",
    placeholder="Example: Computer Network"
)

language = st.selectbox(
    "Select Answer Language",
    [
        "English",
        "Hindi",
        "Hinglish"
    ]
)

question = st.text_area(
    "Enter Your Doubt / Question",
    placeholder="Example: What is an IP address?"
)

if st.button("🤖 Ask AI"):

    if not subject or not question:
        st.warning("Please enter both subject and question.")

    else:
        try:
            api_key = os.getenv("GEMINI_API_KEY")

            if not api_key:
                st.error("Gemini API key nahi mili.")
                st.stop()

            client = genai.Client(api_key=api_key)

            prompt = f"""
You are an AI Doubt-Solving Agent for diploma and college students.

Student Branch: {branch}
Subject: {subject}
Student Question: {question}
Required Answer Language: {language}

Answer the student's question according to the selected language.

If the language is English:
Give the complete answer in simple English.

If the language is Hindi:
Give the complete answer in simple Hindi using Devanagari script.

If the language is Hinglish:
Give the answer in simple Hindi-English mixed language,
normally using English letters.

Use this format:

1. Simple Explanation
2. Example
3. Important Points
4. Short Conclusion

Keep the explanation easy enough for a beginner student.
If the question involves calculations, explain the steps clearly.
"""

            with st.spinner("🤖 AI is solving your doubt..."):

                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=prompt
                )

            st.success("✅ Answer Generated!")

            st.subheader("🤖 AI Answer")
            st.write(response.text)

        except Exception as e:
            st.error("Something went wrong.")
            st.write(str(e))