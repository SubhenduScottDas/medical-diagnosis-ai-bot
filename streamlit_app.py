import streamlit as st
from utils.agents import Cardiologist, Psychologist, Pulmonologist, MultidisciplinaryTeam
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="apikey.env")
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

st.title("Medical Diagnosis Chatbot")

uploaded_file = st.file_uploader("Upload a medical report (.txt)", type="txt")
if uploaded_file:
    medical_report = uploaded_file.read().decode("utf-8")
    st.subheader("Medical Report Preview")
    st.text_area("Report", medical_report, height=200)

    # Run agents
    agents = {
        "Cardiologist": Cardiologist(medical_report),
        "Psychologist": Psychologist(medical_report),
        "Pulmonologist": Pulmonologist(medical_report)
    }

    responses = {}
    for name, agent in agents.items():
        with st.spinner(f"Running {name}..."):
            responses[name] = agent.run()
        st.markdown(f"**{name} Response:**")
        st.write(responses[name])

    # Multidisciplinary Team Diagnosis
    team_agent = MultidisciplinaryTeam(
        cardiologist_report=responses["Cardiologist"],
        psychologist_report=responses["Psychologist"],
        pulmonologist_report=responses["Pulmonologist"]
    )
    final_diagnosis = team_agent.run()
    if final_diagnosis is None:
        final_diagnosis = "No diagnosis generated."
    st.markdown("### Final Diagnosis")
    st.write(final_diagnosis)
else:
    st.info("Please upload a medical report to begin.")