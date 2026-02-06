import streamlit as st
import json
from utils.resume_parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.skill_matcher import match_skills
from utils.scorer import calculate_scores
from utils.roadmap_generator import generate_roadmap

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("📄 AI-Based Resume Analyzer")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

with open("data/job_roles.json") as f:
    job_roles = json.load(f)

selected_role = st.selectbox("Select Job Role", list(job_roles.keys()))

if uploaded_file and selected_role:
    resume_text = extract_text_from_pdf(uploaded_file)

    required_skills = job_roles[selected_role]
    resume_skills = extract_skills(resume_text, required_skills)

    matched, missing = match_skills(resume_skills, required_skills)

    skill_confidence, role_readiness, resume_strength = calculate_scores(
        matched, required_skills
    )

    st.subheader("📊 Scores")
    st.metric("Role Readiness", f"{role_readiness}%")
    st.metric("Resume Strength", resume_strength)

    st.subheader("✅ Matched Skills")
    st.success(", ".join(matched) if matched else "None")

    st.subheader("❌ Missing Skills")
    st.error(", ".join(missing) if missing else "None")

    st.subheader("🧠 Skill Confidence")
    for skill, score in skill_confidence.items():
        st.progress(score / 100, text=f"{skill}: {score}%")

    st.subheader("📅 30-Day Roadmap")
    roadmap = generate_roadmap(missing)
    for step in roadmap:
        st.write(step)
