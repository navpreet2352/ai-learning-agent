import streamlit as st
import os
import google.generativeai as genai

api_key = os.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")

if not api_key:
    st.error("API key missing! Set GEMINI_API_KEY in environment variables or Streamlit secrets.")
    st.stop()

genai.configure(api_key=api_key)

# Rest of your app code...

# Your existing code below...

# App title & tagline
st.title("🎓 AI-Powered Personalized Learning 📚")
st.markdown("✨ Helping underprivileged students learn better through AI ✨")

# Student name
student_name = st.text_input("👤 Enter your name:")

# Subject input
subject = st.selectbox(
    "📘 Select your subject:",
    ["Mathematics", "Science", "English", "History", "Computer Science", "Other"]
)

# Quiz score input
quiz_score = st.number_input("📊 Enter your quiz score (%)", min_value=0, max_value=100)

# Engagement level input
engagement_level = st.selectbox(
    "🔥 Select your engagement level:",
    ["Low", "Medium", "High"]
)

# Button to generate learning plan
if st.button("🚀 Get Personalized Learning Plan"):
    prompt = f"""
    Student name: {student_name}
    Subject: {subject}
    Quiz score: {quiz_score}%
    Engagement level: {engagement_level}

    Create a short, motivating, and step-by-step personalized learning plan
    to help this student improve in {subject}.
    Be encouraging and clear.
    """
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)

    st.subheader(f"🎯 Personalized Learning Plan for {student_name}")
    st.write(response.text)

