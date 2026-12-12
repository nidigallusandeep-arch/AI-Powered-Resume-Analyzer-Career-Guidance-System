
import os
import streamlit as st

from pypdf import PdfReader
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CareerGenie AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 CareerGenie")
st.subheader("AI-Powered Resume Analyzer & Job Recommendation System")

st.markdown("""
Analyze your resume, discover your skills, identify skill gaps,
get job recommendations and practice AI-powered mock interviews.
""")

# ==========================================
# 2. GROQ CONFIGURATION
# ==========================================

api_key = st.sidebar.text_input(
    "Enter Groq API Key",
    type="password"
)

if not api_key:
    st.info("Please enter your Groq API key in the sidebar.")
    st.stop()

try:
    llm = ChatGroq(
        api_key=api_key,
        model="openai/gpt-oss-120b",
        temperature=0.3,
        max_tokens=3000
    )
except Exception as e:
    st.error(f"Groq initialization failed: {e}")
    st.stop()

# ==========================================
# 3. PDF TEXT EXTRACTION
# ==========================================

def extract_resume_text(pdf_file):

    reader = PdfReader(pdf_file)

    if reader.is_encrypted:
        raise ValueError("Password-protected PDFs are not supported.")

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    if not resume_text.strip():
        raise ValueError(
            "No text found. Please upload a text-based PDF."
        )

    return resume_text


# ==========================================
# 4. CREATE AI CHAINS
# ==========================================

parser = StrOutputParser()


def create_chain(prompt_text):

    prompt = ChatPromptTemplate.from_template(prompt_text)

    return prompt | llm | parser


# Resume Analysis

resume_chain = create_chain("""
You are an expert AI Resume Analyzer.

Analyze the following resume.

Resume:
{resume}

Provide:

1. Professional Summary
2. Technical Skills
3. Soft Skills
4. Education
5. Work Experience
6. Projects
7. Strengths
8. Missing Information
9. Suitable Job Roles
10. Resume Quality Score out of 100
11. Improvement Suggestions

Do not invent qualifications or experience.
Use simple English.
""")


# Skills Extraction

skills_chain = create_chain("""
You are an expert technical recruiter.

Extract skills from this resume.

Resume:
{resume}

Categorize into:

1. Programming Languages
2. Machine Learning
3. Deep Learning
4. NLP
5. Generative AI
6. Frameworks and Libraries
7. Databases
8. Data Visualization
9. Other Technical Skills

Only include skills supported by the resume.
""")


# Skill Gap Analysis

skill_gap_chain = create_chain("""
You are an AI Career Guidance Expert.

Resume:
{resume}

Target Job Role:
{job_role}

Provide:

1. Existing Skills
2. Missing or Unverified Skills
3. Skills to Improve
4. Recommended Learning Topics
5. 30-Day Learning Roadmap
6. Practical Projects

Do not invent candidate skills.
Use simple English.
""")


# Job Recommendations

job_chain = create_chain("""
You are an AI Job Recommendation Expert.

Resume:
{resume}

Target Job Role:
{job_role}

Recommend 5 suitable job roles.

For each role explain:

1. Job Title
2. Why suitable
3. Matching Skills
4. Missing Skills
5. Skills to Learn
6. Career Growth Opportunities

These are recommendations, not live vacancies.
Do not invent candidate qualifications.
""")


# Mock Interview Questions

interview_chain = create_chain("""
You are an experienced technical interviewer.

Resume:
{resume}

Target Job Role:
{job_role}

Generate 10 interview questions.

Include:

1. HR Questions
2. Python Questions
3. Machine Learning Questions
4. Deep Learning Questions
5. NLP Questions
6. Generative AI Questions
7. Project-Based Questions

Use simple English.
""")


# Interview Evaluation

evaluation_chain = create_chain("""
You are an expert technical interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate:

1. Technical Correctness
2. Subject Knowledge
3. Clarity
4. Communication Skills
5. Completeness

Provide:

- Score out of 10
- Strengths
- Weaknesses
- Correct Answer
- Improvement Suggestions

Be fair and constructive.
""")


# Resume Improvement

improvement_chain = create_chain("""
You are a professional ATS Resume Writer.

Original Resume:
{resume}

Provide:

1. Improved Professional Summary
2. Technical Skills Suggestions
3. Better Project Descriptions
4. ATS-Friendly Keywords
5. Formatting Suggestions
6. Grammar Improvements
7. Final Improvement Checklist

Do not invent experience, skills or certifications.
Preserve the candidate's real qualifications.
""")


# ==========================================
# 5. SIDEBAR
# ==========================================

st.sidebar.title("CareerGenie Menu")

menu = st.sidebar.radio(
    "Select Feature",
    [
        "Resume Analyzer",
        "Skills Extraction",
        "Skill Gap Analysis",
        "Job Recommendations",
        "AI Mock Interview",
        "Interview Evaluation",
        "Resume Improvements"
    ]
)


# ==========================================
# 6. SESSION STATE
# ==========================================

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "results" not in st.session_state:
    st.session_state.results = {}

if "questions" not in st.session_state:
    st.session_state.questions = ""

if "report" not in st.session_state:
    st.session_state.report = ""


# ==========================================
# 7. RESUME UPLOAD
# ==========================================

st.sidebar.markdown("---")
st.sidebar.subheader("Upload Your Resume")

uploaded_file = st.sidebar.file_uploader(
    "Upload PDF Resume",
    type=["pdf"]
)

if uploaded_file is not None:

    try:
        new_file = (
            uploaded_file.name,
            uploaded_file.size
        )

        if st.session_state.get("uploaded_file") != new_file:

            resume_text = extract_resume_text(uploaded_file)

            st.session_state.resume_text = resume_text
            st.session_state.uploaded_file = new_file
            st.session_state.results = {}
            st.session_state.questions = ""
            st.session_state.report = ""

            st.sidebar.success("Resume uploaded successfully!")

    except Exception as e:
        st.sidebar.error(f"PDF Error: {e}")

# ==========================================
# 8. TARGET JOB ROLE
# ==========================================

job_role = st.sidebar.text_input(
    "Target Job Role",
    value="AI/ML Engineer"
)


# ==========================================
# 9. CHECK RESUME
# ==========================================

if not st.session_state.resume_text:

    st.info("👈 Upload your PDF resume to get started.")

    st.markdown("""
    ### Features

    - 📄 AI Resume Analysis
    - 🧠 Skills Extraction
    - 🎯 Skill Gap Analysis
    - 💼 Job Recommendations
    - 🎤 AI Mock Interviews
    - 📊 Interview Evaluation
    - ✨ Resume Improvements
    """)

    st.stop()


# ==========================================
# 10. RESUME ANALYZER
# ==========================================

if menu == "Resume Analyzer":

    st.header("📄 AI Resume Analysis")

    if st.button("Analyze My Resume", use_container_width=True):

        with st.spinner("Analyzing your resume with Groq AI..."):

            try:
                result = resume_chain.invoke({
                    "resume": st.session_state.resume_text
                })

                st.session_state.results["Resume Analysis"] = result

            except Exception as e:
                st.error(f"Analysis Error: {e}")

    if "Resume Analysis" in st.session_state.results:
        st.markdown(st.session_state.results["Resume Analysis"])


# ==========================================
# 11. SKILLS EXTRACTION
# ==========================================

elif menu == "Skills Extraction":

    st.header("🧠 Technical Skills Extraction")

    if st.button("Extract Skills", use_container_width=True):

        with st.spinner("Extracting skills..."):

            try:
                result = skills_chain.invoke({
                    "resume": st.session_state.resume_text
                })

                st.session_state.results["Skills"] = result

            except Exception as e:
                st.error(f"Skills Error: {e}")

    if "Skills" in st.session_state.results:
        st.markdown(st.session_state.results["Skills"])


# ==========================================
# 12. SKILL GAP ANALYSIS
# ==========================================

elif menu == "Skill Gap Analysis":

    st.header("🎯 Skill Gap Analysis")

    if st.button("Analyze Skill Gaps", use_container_width=True):

        with st.spinner("Analyzing skill gaps..."):

            try:
                result = skill_gap_chain.invoke({
                    "resume": st.session_state.resume_text,
                    "job_role": job_role
                })

                st.session_state.results["Skill Gap"] = result

            except Exception as e:
                st.error(f"Skill Gap Error: {e}")

    if "Skill Gap" in st.session_state.results:
        st.markdown(st.session_state.results["Skill Gap"])


# ==========================================
# 13. JOB RECOMMENDATIONS
# ==========================================

elif menu == "Job Recommendations":

    st.header("💼 AI Job Recommendations")

    if st.button("Recommend Jobs", use_container_width=True):

        with st.spinner("Finding suitable career roles..."):

            try:
                result = job_chain.invoke({
                    "resume": st.session_state.resume_text,
                    "job_role": job_role
                })

                st.session_state.results["Job Recommendations"] = result

            except Exception as e:
                st.error(f"Job Recommendation Error: {e}")

    if "Job Recommendations" in st.session_state.results:
        st.markdown(st.session_state.results["Job Recommendations"])


# ==========================================
# 14. MOCK INTERVIEW
# ==========================================

elif menu == "AI Mock Interview":

    st.header("🎤 AI Mock Interview")

    if st.button("Generate Interview Questions", use_container_width=True):

        with st.spinner("Preparing interview questions..."):

            try:
                questions = interview_chain.invoke({
                    "resume": st.session_state.resume_text,
                    "job_role": job_role
                })

                st.session_state.questions = questions

            except Exception as e:
                st.error(f"Interview Error: {e}")

    if st.session_state.questions:
        st.markdown("### Your Interview Questions")
        st.markdown(st.session_state.questions)


# ==========================================
# 15. INTERVIEW EVALUATION
# ==========================================

elif menu == "Interview Evaluation":

    st.header("📊 Interview Answer Evaluation")

    question = st.text_area(
        "Enter Interview Question",
        placeholder="What is Machine Learning?"
    )

    answer = st.text_area(
        "Enter Your Answer",
        placeholder="Type your answer here..."
    )

    if st.button("Evaluate My Answer", use_container_width=True):

        if not question.strip() or not answer.strip():

            st.warning("Please enter both question and answer.")

        else:

            with st.spinner("Evaluating your answer..."):

                try:
                    result = evaluation_chain.invoke({
                        "question": question,
                        "answer": answer
                    })

                    st.session_state.results["Interview Evaluation"] = result

                except Exception as e:
                    st.error(f"Evaluation Error: {e}")

    if "Interview Evaluation" in st.session_state.results:
        st.markdown(
            st.session_state.results["Interview Evaluation"]
        )


# ==========================================
# 16. RESUME IMPROVEMENTS
# ==========================================

elif menu == "Resume Improvements":

    st.header("✨ Resume Improvement Suggestions")

    if st.button("Improve My Resume", use_container_width=True):

        with st.spinner("Generating resume improvements..."):

            try:
                result = improvement_chain.invoke({
                    "resume": st.session_state.resume_text
                })

                st.session_state.results["Improvements"] = result

            except Exception as e:
                st.error(f"Improvement Error: {e}")

    if "Improvements" in st.session_state.results:
        st.markdown(st.session_state.results["Improvements"])


# ==========================================
# 17. DOWNLOAD ANALYSIS REPORT
# ==========================================

st.sidebar.markdown("---")
st.sidebar.subheader("Download Report")

if st.sidebar.button("Generate Complete Report"):

    if not st.session_state.results:

        st.sidebar.warning("Please analyze your resume first.")

    else:

        report = "CAREERGENIE - RESUME ANALYSIS REPORT\n\n"

        report += f"Target Job Role: {job_role}\n\n"

        for title, content in st.session_state.results.items():

            report += "\n" + "=" * 50 + "\n"
            report += title.upper() + "\n"
            report += "=" * 50 + "\n"
            report += content + "\n"

        if st.session_state.questions:

            report += "\nMOCK INTERVIEW QUESTIONS\n"
            report += st.session_state.questions

        st.session_state.report = report


if st.session_state.report:

    st.sidebar.download_button(
        label="⬇️ Download Report",
        data=st.session_state.report,
        file_name="CareerGenie_Report.txt",
        mime="text/plain",
        use_container_width=True
    )


# ==========================================
# 18. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    "<center>Developed using Python, LangChain and Groq LLM 🤖</center>",
    unsafe_allow_html=True
)
