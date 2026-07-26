import streamlit as st
import os
from src.crew import LeoTutorCrew

st.set_page_config(
    page_title="Leo: Multi-Agent AI Tutor",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Leo: Multi-Agent AI Tutor")
st.markdown("Collaborative multi-agent system where specialized agents plan, teach, quiz, and evaluate students.")

# ইউজার ইনপুট সেকশন
st.sidebar.header("Study Session Settings")
topic = st.sidebar.text_input("Enter a topic you want to learn:", "Quantum Computing Basics")
student_answer = st.sidebar.text_area("Your answer for evaluation (if any):", "Quantum computing uses qubits instead of classical bits.")

if st.button("Start Tutoring Session 🚀"):
    if not topic.strip():
        st.warning("Please enter a valid topic first!")
    else:
        with st.spinner("Leo's agents (Coordinator, Explainer, Quiz Master, Evaluator) are collaborating... Please wait."):
            try:

                tutor_crew = LeoTutorCrew(topic=topic, student_answer=student_answer)
                result = tutor_crew.run()
                
                st.success("Session completed successfully!")
                
                st.subheader("📌 Final Collaboration Output & Handoff Results:")
                st.markdown(str(result))
                
            except Exception as e:
                st.error(f"An error occurred: {e}")