import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
import json
from datetime import datetime

# -------------------------------------------------
# Load Environment Variables
# -------------------------------------------------
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("❌ GEMINI_API_KEY not found in .env file")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="AI-Powered Course Recommendation Agent",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------------------------
# Header
# -------------------------------------------------
st.title("🎓 AI-Powered Course Recommendation Agent")

st.info(
    """
This application recommends a personalized learning roadmap
based on a student's background, skills, and career goals
using Google's Gemini AI.
"""
)

st.write("### 🛠 Technologies Used")

tech1, tech2, tech3, tech4 = st.columns(4)

tech1.metric("Language", "Python")
tech2.metric("Framework", "Streamlit")
tech3.metric("AI Model", "Gemini 2.5 Flash")
tech4.metric("Storage", "JSON")

st.markdown("---")

# -------------------------------------------------
# Load Course Catalogue
# -------------------------------------------------
try:
    with open("course_catalog.json", "r", encoding="utf-8") as file:
        course_catalog = json.load(file)
except Exception as e:
    st.error(f"Unable to load course_catalog.json\n\n{e}")
    st.stop()

# -------------------------------------------------
# Load Sample Profiles
# -------------------------------------------------
try:
    with open("sample_profiles.json", "r", encoding="utf-8") as file:
        sample_profiles = json.load(file)
except Exception as e:
    st.error(f"Unable to load sample_profiles.json\n\n{e}")
    st.stop()

# -------------------------------------------------
# Sidebar
# -------------------------------------------------
st.sidebar.title("📌 Navigation")

option = st.sidebar.radio(
    "Choose Input Method",
    ["Manual Input", "Sample Profile"]
)

st.sidebar.markdown("---")

st.sidebar.subheader("ℹ About")

st.sidebar.write("""
**AI Course Recommendation Agent**

This AI application recommends a
personalized learning roadmap
based on a student's profile.

### Technologies

- Python
- Streamlit
- Google Gemini API
- JSON
""")

st.sidebar.markdown("---")

st.sidebar.success("Developed for AI Product Development")

# -------------------------------------------------
# Student Details
# -------------------------------------------------

if option == "Manual Input":

    st.header("👨‍🎓 Student Details")

    name = st.text_input(
        "Student Name",
        placeholder="Enter Student Name"
    )

    background = st.text_input(
        "Educational Background",
        placeholder="Computer Science Graduate"
    )

    skills = st.text_input(
        "Known Skills",
        placeholder="Java, SQL, Python"
    )

    goal = st.text_input(
        "Career Goal",
        placeholder="Java Backend Developer"
    )

else:

    st.header("📂 Sample Profiles")

    profile_names = [
        f"{p['name']} - {p['goal']}"
        for p in sample_profiles
    ]

    selected = st.selectbox(
        "Choose Profile",
        profile_names
    )

    profile = sample_profiles[
        profile_names.index(selected)
    ]

    name = profile["name"]
    background = profile["background"]
    skills = ", ".join(profile["skills"])
    goal = profile["goal"]

    st.success("Sample Profile Loaded Successfully")

    st.write("### Student Profile")

    c1, c2 = st.columns(2)

    with c1:
        st.write(f"**Name:** {name}")
        st.write(f"**Background:** {background}")

    with c2:
        st.write(f"**Skills:** {skills}")
        st.write(f"**Career Goal:** {goal}")

st.markdown("---")

# -------------------------------------------------
# Skill Gap Analysis
# -------------------------------------------------

st.subheader("📊 Skill Gap Analysis")

career_skill_map = {

    "Java Backend Developer": [
        "Java",
        "Java Collections",
        "JDBC",
        "Spring Boot",
        "REST APIs",
        "SQL"
    ],

    "Frontend Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React"
    ],

    "AI Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "NLP"
    ],

    "Data Analyst": [
        "Excel",
        "SQL",
        "Python",
        "Power BI",
        "Statistics"
    ]

}

current_skills = [
    s.strip()
    for s in skills.split(",")
    if s.strip()
]

goal = goal.strip()

required_skills = career_skill_map.get(goal, [])

missing_skills = []

for skill in required_skills:

    if skill.lower() not in [
        s.lower()
        for s in current_skills
    ]:
        missing_skills.append(skill)

col1, col2 = st.columns(2)

with col1:

    st.success("✅ Current Skills")

    if current_skills:

        for skill in current_skills:
            st.write(f"• {skill}")

    else:
        st.write("No skills entered.")

with col2:

    st.warning("📘 Skills to Learn")

    if missing_skills:

        for skill in missing_skills:
            st.write(f"• {skill}")

    else:
        st.write("🎉 No skill gap found!")

st.markdown("---")

# -------------------------------------------------
# Generate Recommendation
# -------------------------------------------------

st.header("🤖 Generate AI Recommendation")

generate = st.button(
    "🚀 Generate Learning Path",
    use_container_width=True
)

if generate:

    # -----------------------------
    # Validation
    # -----------------------------
    if not name.strip():
        st.error("Please enter Student Name.")
        st.stop()

    if not background.strip():
        st.error("Please enter Educational Background.")
        st.stop()

    if not skills.strip():
        st.error("Please enter Known Skills.")
        st.stop()

    if not goal.strip():
        st.error("Please enter Career Goal.")
        st.stop()

    # -----------------------------
    # Prompt
    # -----------------------------
    prompt = f"""
You are an expert AI Career Mentor.

Recommend a personalized learning roadmap.

Student Details

Name: {name}

Background: {background}

Current Skills:
{skills}

Career Goal:
{goal}

Missing Skills:
{', '.join(missing_skills) if missing_skills else "None"}

Available Course Catalogue:

{json.dumps(course_catalog, indent=2)}

Instructions:

1. Recommend courses in proper learning order.

2. Explain why each course is important.

3. Mention prerequisites.

4. Mention duration.

5. Mention difficulty level.

6. Keep explanations simple.

7. Recommend courses mainly for missing skills.

8. End with one motivational tip.

9. Format the response using headings and bullet points.

"""

    # -----------------------------
    # Gemini API
    # -----------------------------
    with st.spinner("Generating Personalized Learning Roadmap..."):

        try:

            response = model.generate_content(prompt)

            recommendation = response.text

        except Exception as e:

            st.error(f"Gemini API Error\n\n{e}")

            st.stop()

    # -----------------------------
    # Success Message
    # -----------------------------
    st.success("✅ Recommendation Generated Successfully!")

    st.balloons()

    st.markdown("---")

    # -----------------------------
    # Recommendation
    # -----------------------------
    st.header("📚 Personalized Learning Roadmap")

    st.markdown(recommendation)

    st.markdown("---")

    # -----------------------------
    # Student Summary
    # -----------------------------
    st.subheader("👤 Student Summary")

    col1, col2 = st.columns(2)

    with col1:

        st.info(f"**Student Name:** {name}")

        st.info(f"**Background:** {background}")

    with col2:

        st.info(f"**Career Goal:** {goal}")

        st.info(f"**Skills:** {skills}")

    st.markdown("---")

    # -----------------------------
    # Skill Gap Summary
    # -----------------------------
    st.subheader("📈 Skill Gap Summary")

    if missing_skills:

        st.warning(
            f"You should focus on learning **{len(missing_skills)}** additional skill(s)."
        )

        for skill in missing_skills:

            st.write(f"✅ {skill}")

    else:

        st.success(
            "Excellent! No major skill gaps were detected."
        )

    st.markdown("---")

        # -------------------------------------------------
    # Save Recommendation
    # -------------------------------------------------

    os.makedirs("output", exist_ok=True)

    output = {

        "generated_on": datetime.now().strftime("%d-%m-%Y %I:%M %p"),

        "student_name": name,

        "background": background,

        "skills": current_skills,

        "career_goal": goal,

        "missing_skills": missing_skills,

        "recommendation": recommendation

    }

    output_path = "output/recommendation.json"

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            output,
            file,
            indent=4,
            ensure_ascii=False
        )

    st.success("💾 Recommendation saved successfully!")

    st.code(output_path)

    # -------------------------------------------------
    # Download Recommendation
    # -------------------------------------------------

    with open(
        output_path,
        "r",
        encoding="utf-8"
    ) as file:

        st.download_button(

            label="📥 Download Recommendation (JSON)",

            data=file,

            file_name="recommendation.json",

            mime="application/json"

        )

    st.markdown("---")

    # -------------------------------------------------
    # Additional Insights
    # -------------------------------------------------

    st.subheader("📌 Recommendation Insights")

    total_courses = len(course_catalog)

    st.write(f"📚 Courses available in catalogue: **{total_courses}**")

    st.write(f"🎯 Career Goal: **{goal}**")

    st.write(f"📘 Missing Skills Identified: **{len(missing_skills)}**")

    if missing_skills:

        st.info(
            "The AI generated the roadmap by prioritizing "
            "the missing skills required for your career goal."
        )

    else:

        st.success(
            "Your current skills already match the selected career goal."
        )

    st.markdown("---")

    # -------------------------------------------------
    # Feedback
    # -------------------------------------------------

    st.subheader("⭐ Feedback")

    feedback = st.radio(

        "Was this recommendation helpful?",

        [

            "⭐⭐⭐⭐⭐ Excellent",

            "⭐⭐⭐⭐ Good",

            "⭐⭐⭐ Average",

            "⭐⭐ Needs Improvement"

        ]

    )

    if st.button("Submit Feedback"):

        st.success("Thank you for your feedback!")

    st.markdown("---")

    # -------------------------------------------------
    # Reset Button
    # -------------------------------------------------

    if st.button("🔄 Generate Another Recommendation"):

        st.rerun()

# -------------------------------------------------
# Footer
# -------------------------------------------------

st.markdown("---")

footer1, footer2, footer3 = st.columns(3)

with footer1:

    st.write("👩‍💻 Developed By")

    st.success("Akshata T. Rathod")

with footer2:

    st.write("🤖 AI Model")

    st.success("Google Gemini 2.5 Flash")

with footer3:

    st.write("⚡ Framework")

    st.success("Streamlit")

st.caption(
    f"© {datetime.now().year} AI-Powered Course Recommendation Agent"
)