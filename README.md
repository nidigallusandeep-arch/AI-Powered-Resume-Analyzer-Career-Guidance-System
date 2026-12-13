# CareerGenie – AI-Powered Resume Analyzer & Job Recommendation System

## 🚀 Live Demo

Experience CareerGenie here:

🔗 **[Launch CareerGenie – Live Streamlit App](https://ai-powered-resume-analyzer-career-guidance-system-zjnrcj6wcpfo.streamlit.app/)**

Try uploading your resume and explore AI-powered resume analysis, skill gap identification, job recommendations, and interview preparation.

## Overview

CareerGenie is a Generative AI-based application that helps job seekers analyze their resumes, identify skill gaps, explore suitable job roles, and prepare for interviews.

Users can upload their resumes in PDF format. The application extracts resume content and uses a Large Language Model (LLM) through LangChain and Groq to generate personalized feedback and recommendations.

## Features

- **Resume Analysis:** Analyzes resume content and provides feedback.
- **Skills Extraction:** Identifies technical and soft skills.
- **Skill Gap Analysis:** Identifies missing skills for a target job role.
- **Job Recommendations:** Suggests suitable job roles based on resume skills.
- **AI Mock Interview:** Generates interview questions based on the resume and target role.
- **Interview Evaluation:** Evaluates answers and provides scores and feedback.
- **Resume Improvements:** Suggests improvements for better resume quality and ATS readability.
- **Report Download:** Allows users to download their analysis report.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | Manages LLM workflows and prompts |
| Groq API | Provides LLM inference |
| LLM | Understands and generates text |
| PyPDF | Extracts text from PDF resumes |
| Streamlit | Builds the web application |

## Project Workflow

1. Upload a resume in PDF format.
2. Extract text using PyPDF.
3. Process the resume using LangChain.
4. Generate analysis using the Groq LLM.
5. Extract skills and identify skill gaps.
6. Recommend suitable job roles.
7. Generate mock interview questions.
8. Evaluate interview answers.
9. Generate resume improvement suggestions and a report.

## Project Structure

```text
CareerGenie/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nidigallusandeep-arch/AI-Powered-Resume-Analyzer-Career-Guidance-System.git
```

### 2. Navigate to the project folder

```bash
cd AI-Powered-Resume-Analyzer-Career-Guidance-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get your Groq API key

Create an API key from:

https://console.groq.com/keys

Keep your API key private.

### 5. Run the application

```bash
streamlit run app.py
```

## Requirements

```text
streamlit
langchain
langchain-groq
langchain-core
pypdf
```

## Limitations

- The application works best with text-based PDF resumes.
- Scanned PDFs may require OCR for text extraction.
- Job recommendations are AI-generated role suggestions, not verified live job vacancies.
- AI-generated feedback may need human review.

## Future Enhancements

- Real-time job vacancy integration.
- Resume scoring improvements.
- More resume formats such as DOCX.
- Interactive mock interview sessions.
- User authentication and resume history.

## Project Objective

The main objective of CareerGenie is to help job seekers improve their resumes, understand their skill gaps, explore suitable career opportunities, and prepare for interviews using Generative AI.

## Author

**Sandeep**

GitHub: https://github.com/nidigallusandeep-arch

---

⭐ If you find this project useful, consider giving it a star on GitHub!
