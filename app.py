
import streamlit as st
import PyPDF2
from google import genai
GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=GEMINI_API_KEY)

# -------------------------
# PAGE CONFIG
# ------------------------- 

st.set_page_config(
    page_title="CampusCopilot",
    page_icon="🎓",
    layout="wide"
)
st.markdown("""
<style>
.stButton button {
    width: 100%;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)
# -------------------------
# SIDEBAR
# -------------------------

page = st.sidebar.selectbox(
    "Choose",
    [
        "Home",
        "Career Guidance",
        "Resume Review",
        "Interview Prep",
        "Project Ideas",
        "Ask CampusCopilot",
        "Skill Gap Analyzer",
        "Learning Roadmap",
        "Certification Recommender",
        "Career Quiz"
    ]
)

# -------------------------
# HOME PAGE
# -------------------------
if page == "Home":

    st.title("🎓 CampusCopilot")

    st.subheader(
        "Your Personal Career Assistant"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Career Paths",
            "10+"
        )

    with col2:
        st.metric(
            "Interview Questions",
            "100+"
        )

    with col3:
        st.metric(
            "Project Ideas",
            "50+"
        )

    st.divider()

    st.success(
        "🚀 Build Skills. Build Projects. Build Your Career."
    )

    st.info(
        "Upload your resume, discover career paths, identify skill gaps, and prepare for interviews."
    )

        
# -------------------------
# CAREER GUIDANCE
# -------------------------

elif page == "Career Guidance":

    st.title("🚀 Career Guidance")

    career = st.text_input(
        "What career do you want?"
    )

    if st.button("Generate Roadmap"):

        if career.lower() == "ai engineer":

            st.write("""
### AI Engineer Roadmap

✅ Python

✅ Machine Learning

✅ Deep Learning

✅ LLMs

✅ Projects

✅ Internships
""")

        elif career.lower() == "data analyst":

            st.write("""
### Data Analyst Roadmap

✅ Excel

✅ SQL

✅ Python

✅ Power BI

✅ Projects

✅ Internships
""")

        elif career.lower() == "software developer":

            st.write("""
### Software Developer Roadmap

✅ Java

✅ DSA

✅ OOP

✅ SQL

✅ Projects

✅ Internships
""")

        else:

            st.info(
                "Roadmap coming soon!"
            )

# -------------------------
# RESUME REVIEW
# -------------------------

elif page == "Resume Review":

    st.title("📄 Resume Review")

    uploaded_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        pdf_reader = PyPDF2.PdfReader(
            uploaded_file
        )

        resume_text = ""

        for page_pdf in pdf_reader.pages:

            text = page_pdf.extract_text()

            if text:
                resume_text += text

        st.success(
            "Resume uploaded successfully!"
        )

        st.subheader(
            "Resume Content"
        )

        st.text_area(
            "Extracted Text",
            resume_text,
            height=300
        )

        if st.button(
            "Analyze Resume"
        ):

            score = 0

            if "python" in resume_text.lower():
                score += 2

            if "project" in resume_text.lower():
                score += 2

            if "certificate" in resume_text.lower():
                score += 2

            if "internship" in resume_text.lower():
                score += 2

            if "skill" in resume_text.lower():
                score += 2

            # ATS SCORE

            st.subheader("⭐ ATS Score")

            st.progress(score / 10)

            st.metric(
                "Score",
                f"{score}/10"
            )
            

            # RESUME STRENGTH

            st.subheader(
                "💪 Resume Strength"
            )

            if score >= 8:

                st.success(
                    "Strong Resume"
                )

            elif score >= 5:

                st.warning(
                    "Average Resume"
                )

            else:

                st.error(
                    "Weak Resume"
                )

            # REPORT CARD

            st.subheader(
                "📋 Resume Report Card"
            )

            education = (
                "education" in resume_text.lower()
            )

            projects = (
                "project" in resume_text.lower()
            )

            skills_section = (
                "skill" in resume_text.lower()
            )

            internships = (
                "internship" in resume_text.lower()
            )

            st.write(
                f"Education: {'✅' if education else '❌'}"
            )

            st.write(
                f"Projects: {'✅' if projects else '❌'}"
            )

            st.write(
                f"Skills: {'✅' if skills_section else '❌'}"
            )

            st.write(
                f"Internships: {'✅' if internships else '❌'}"
            )

            # IMPROVEMENTS

            st.subheader(
                "🚀 Improvement Suggestions"
            )

            suggestions = []

            if not education:
                suggestions.append(
                    "Add an Education section."
                )

            if not projects:
                suggestions.append(
                    "Add at least 2 projects."
                )

            if not skills_section:
                suggestions.append(
                    "Add a Skills section."
                )

            if not internships:
                suggestions.append(
                    "Add internships or training."
                )

            if suggestions:

                for item in suggestions:
                    st.warning(item)

            else:

                st.success(
                    "Excellent resume structure!"
                )
            report = f"""
             Resume Score: {score}/10

             Education: {'Yes' if education else 'No'}
             Projects: {'Yes' if projects else 'No'}
             Skills: {'Yes' if skills_section else 'No'}
             Internships: {'Yes' if internships else 'No'}
             """

            st.download_button(
    "📄 Download Resume Report",
    report,
    file_name="resume_report.txt"
)
            # CAREER RECOMMENDATION

            st.subheader(
                "🎯 Recommended Career"
            )

            if "machine learning" in resume_text.lower():

                st.success(
                    "AI Engineer"
                )

            elif "sql" in resume_text.lower():

                st.success(
                    "Data Analyst"
                )

            elif "java" in resume_text.lower():

                st.success(
                    "Software Developer"
                )

            else:

                st.info(
                    "General IT Career Path"
                )

            # LEARNING PATH

            st.subheader(
                "📚 What Should You Learn Next?"
            )

            if "machine learning" in resume_text.lower():

                st.write("""
✅ Python

✅ Deep Learning

✅ LangChain

✅ LLMs

✅ AI Projects
""")

            elif "sql" in resume_text.lower():

                st.write("""
✅ Excel

✅ Power BI

✅ Python

✅ Dashboard Projects
""")

            elif "java" in resume_text.lower():

                st.write("""
✅ DSA

✅ OOP

✅ Databases

✅ Web Development
""")

            else:

                st.write("""
✅ Programming Basics

✅ SQL

✅ Git & GitHub

✅ Projects
""")

# -------------------------
# INTERVIEW PREP
# -------------------------

elif page == "Interview Prep":

    st.title("🎤 Interview Prep")

    skill = st.selectbox(
        "Choose a Skill",
        [
            "Python",
            "SQL",
            "Java",
            "Machine Learning"
        ]
    )

    if st.button(
        "Generate Questions"
    ):

        if skill == "Python":

            st.write("""
1. What is Python?

2. What are lists?

3. What is OOP?

4. What is a dictionary?

5. What are decorators?
""")

        elif skill == "SQL":

            st.write("""
1. What is SQL?

2. What is a JOIN?

3. What is a Primary Key?

4. What is Normalization?

5. Difference between WHERE and HAVING?
""")

        elif skill == "Java":

            st.write("""
1. What is JVM?

2. What is JDK?

3. What is OOP?

4. What is Inheritance?

5. What is Polymorphism?
""")

        elif skill == "Machine Learning":

            st.write("""
1. What is Machine Learning?

2. What is Overfitting?

3. What is a Model?

4. What is Supervised Learning?

5. What is Accuracy?
""")

# -------------------------
# PROJECT IDEAS
# -------------------------

elif page == "Project Ideas":

    st.title("💡 Project Ideas Generator")

    domain = st.selectbox(
        "Choose Domain",
        [
            "AI",
            "Data Science",
            "Web Development",
            "Cyber Security"
        ]
    )

    if st.button("Generate Ideas"):

        if domain == "AI":

            st.write("""
### Beginner
• Resume Analyzer
• Study Planner

### Intermediate
• AI Interview Coach
• Career Recommendation System

### Advanced
• CampusCopilot AI Assistant
• Medical Diagnosis Assistant
""")

        elif domain == "Data Science":

            st.write("""
### Beginner
• Sales Dashboard
• Student Performance Analysis

### Intermediate
• Customer Segmentation
• Stock Market Analysis

### Advanced
• Predictive Analytics Platform
""")

        elif domain == "Web Development":

            st.write("""
### Beginner
• Portfolio Website
• Blog Website

### Intermediate
• E-Commerce Website
• Learning Management System

### Advanced
• Job Portal Platform
""")

        elif domain == "Cyber Security":

            st.write("""
### Beginner
• Password Strength Checker

### Intermediate
• Network Scanner

### Advanced
• Vulnerability Detection System
""")
    project_text = ""

    if domain == "AI":

     project_text = """
    Resume Analyzer
    Study Planner
    AI Interview Coach
    Career Recommendation System
    CampusCopilot AI Assistant
    Medical Diagnosis Assistant
    """

    elif domain == "Data Science":

        project_text = """
    Sales Dashboard
    Student Performance Analysis
    Customer Segmentation
    Stock Market Analysis
    Predictive Analytics Platform
    """

    elif domain == "Web Development":

        project_text = """
    Portfolio Website
    Blog Website
    E-Commerce Website
    Learning Management System
    Job Portal Platform
    """

    elif domain == "Cyber Security":

        project_text = """
    Password Strength Checker
    Network Scanner
    Vulnerability Detection System
    """

    st.download_button(
    "📥 Download Project Ideas",
    project_text,
    file_name="project_ideas.txt"
)
# -------------------------
# ASK CAMPUSCOPILOT
# -------------------------

elif page == "Ask CampusCopilot":

    st.title("🤖 Ask CampusCopilot AI")

    question = st.text_area(
        "Ask anything about careers, skills, projects, resumes, internships, or interviews"
    )

    if st.button("Ask AI"):

        if question:

            with st.spinner("Thinking..."):

                try:

                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=question
                    )

                    st.success("Answer")

                    st.write(response.text)

                except Exception as e:

                    st.error(f"Error: {e}")

    

# -------------------------
# SKILL GAP ANALYZER
# -------------------------

elif page == "Skill Gap Analyzer":

    st.title("🎯 Skill Gap Analyzer")

    career = st.selectbox(
        "Choose Career Goal",
        [
            "AI Engineer",
            "Data Analyst",
            "Software Developer"
        ]
    )

    skills = st.text_area(
        "Enter your current skills (comma separated)"
    )

    if st.button("Analyze Skills"):

        user_skills = [
            skill.strip().lower()
            for skill in skills.split(",")
        ]

        if career == "AI Engineer":

            required = [
                "python",
                "machine learning",
                "deep learning",
                "sql"
            ]

        elif career == "Data Analyst":

            required = [
                "excel",
                "sql",
                "python",
                "power bi"
            ]

        else:

            required = [
                "java",
                "dsa",
                "oop",
                "sql"
            ]

        missing = []

        for skill in required:

            if skill not in user_skills:
                missing.append(skill)

        st.subheader("Missing Skills")

        if missing:

            for skill in missing:
                st.write("❌", skill)

        else:

            st.success(
                "You already have all required skills!"
            )

        match_percentage = (
            (len(required) - len(missing))
            / len(required)
        ) * 100

        st.subheader("Career Match")

        st.progress(
            int(match_percentage)
        )

        st.write(
            f"{match_percentage:.0f}% Match"
        )

# -------------------------
# LEARNING ROADMAP
# -------------------------

elif page == "Learning Roadmap":

    st.title("🗺️ Learning Roadmap Generator")

    career = st.selectbox(
        "Choose Career",
        [
            "AI Engineer",
            "Data Analyst",
            "Software Developer"
        ]
    )
    
    if st.button("Generate Roadmap"):

        if career == "AI Engineer":

            roadmap = [
                "Python Fundamentals",
                "SQL Basics",
                "Machine Learning",
                "Deep Learning",
                "Build AI Projects",
                "Internship Preparation"
            ]

        elif career == "Data Analyst":

            roadmap = [
                "Excel",
                "SQL",
                "Python",
                "Power BI",
                "Projects",
                "Interview Preparation"
            ]

        else:

            roadmap = [
                "Programming Basics",
                "DSA",
                "OOP",
                "Databases",
                "Projects",
                "Interview Preparation"
            ]

        for i, step in enumerate(
            roadmap,
            start=1
        ):
            st.write(
                f"Month {i}: {step}"
            )

        roadmap_text = "\n".join(roadmap)

        st.download_button(
        label="📥 Download Roadmap",
        data=roadmap_text,
        file_name="roadmap.txt",
        mime="text/plain"
    )
elif page == "Certification Recommender":

    st.title("🏆 Certification Recommender")

    career = st.selectbox(
        "Choose Career",
        [
            "AI Engineer",
            "Data Analyst",
            "Software Developer"
        ]
    )

    if career == "AI Engineer":

        st.write("""
✅ Google AI Essentials

✅ Machine Learning Specialization

✅ DeepLearning.AI Courses
""")

    elif career == "Data Analyst":

        st.write("""
✅ Google Data Analytics

✅ Microsoft Power BI

✅ SQL for Data Analysis
""")

    else:

        st.write("""
✅ Java Programming

✅ Data Structures

✅ Software Engineering Foundations
""")
        
elif page == "Career Quiz":

        st.title("🧠 Career Quiz")
        q1 = st.radio(
        "Which do you enjoy more?",
        [
            "Programming",
            "Data Analysis",
            "AI Models"
        ]
    ) 
        if st.button("Get Recommendation"):

         if q1 == "AI Models":
            st.success("Recommended Career: AI Engineer")

        elif q1 == "Data Analysis":
            st.success("Recommended Career: Data Analyst")

        else:
            st.success("Recommended Career: Software Developer")
        st.divider()

st.caption(
    "CampusCopilot © 2026 | Built by Muskan"
)