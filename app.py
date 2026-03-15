import streamlit as st
import pdfplumber
from skills import skills_list


# ---------- PAGE SETTINGS ----------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")


# ---------- FUNCTIONS ----------

def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text.lower()


def extract_skills(text):
    found = []
    for skill in skills_list:
        if skill in text:
            found.append(skill)
    return found


# ---------- SIDEBAR ----------

st.sidebar.title("About Project")

st.sidebar.info(
"""
AI Resume Analyzer

Features:
✔ Resume Skill Detection  
✔ Missing Skills Suggestion  
✔ Resume Score  

Built with Python + Streamlit
"""
)

# ---------- MAIN UI ----------

st.title("📄 AI Resume Analyzer")

st.write("Upload your resume and analyze your skills instantly.")

# ---------- USER INPUT ----------

name = st.text_input("Enter Your Name")
surname = st.text_input("Enter Your Surname")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

# ---------- VALIDATION ----------

if name == "" or surname == "":
    st.warning("Please enter your Name and Surname before uploading resume.")

# ---------- MAIN LOGIC ----------

if uploaded_file is not None and name != "" and surname != "":

    st.success(f"Resume uploaded successfully for {name} {surname}")

    resume_text = extract_text(uploaded_file)

    skills_found = extract_skills(resume_text)

    job_skills = [
        "python",
        "sql",
        "machine learning",
        "power bi",
        "excel",
        "data analysis",
        "deep learning"
    ]

    missing_skills = list(set(job_skills) - set(skills_found))

    score = len(skills_found) * 10

    col1, col2 = st.columns(2)

    # ---------- SKILLS FOUND ----------
    with col1:
        st.subheader(f"✅ Skills found in Resume of {name} {surname}")

        if skills_found:
            for skill in skills_found:
                st.write("✔", skill)
        else:
            st.write("No skills detected")

    # ---------- MISSING SKILLS ----------
    with col2:
        st.subheader("❌ Missing Skills")

        if missing_skills:
            for skill in missing_skills:
                st.write("❌", skill)
        else:
            st.success("Great! You have all required skills.")

    # ---------- SCORE ----------
    st.subheader("📊 Resume Score")

    st.progress(min(score, 100))

    st.write(f"Score: {min(score,100)}/100")