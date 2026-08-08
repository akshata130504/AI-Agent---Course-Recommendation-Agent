# AI-Agent---Course-Recommendation-Agent

# 📚 Course Recommendation Agent

## 🚀 Overview
The Course Recommendation Agent is an AI-powered application that suggests a personalized learning path based on a student’s background, current skills, and career goals.

It analyzes the user’s existing skills, identifies missing skills, and recommends a structured sequence of courses with explanations.

## 🎯 Features
- Takes user input (Name, Background, Skills, Career Goal)
- Performs skill gap analysis
- Recommends ordered learning path
- Explains why each course is suggested
- Uses course prerequisites for sequencing
- Stores output in JSON format
- Simple UI built with Streamlit


## 🧠 How It Works
1. User enters details:
   - Name
   - Background
   - Skills
   - Career Goal  

2. System processes:
   - Matches skills with required skills for the role  
   - Identifies missing skills  
   - Maps missing skills to relevant courses  

3. Output:
   - Personalized course roadmap  
   - Step-by-step learning path with explanations  

## 📂 Project Structure

project/
│── app.py
│── course_catalog.json
│── student_profiles.json
│── requirements.txt
│── .env
│── .gitignore
│── output/
│ └── recommendation.json

## 📊 Sample Input

      ```json
     {
         "name": "Akshata",
         "background": "CSE",
         "skills": ["Java", "SQL"],
         "goal": "Java Backend Developer"
     }

## 📈 Sample Output (recommendation.json)

{
  "generated_on": "07-08-2026 09:28 PM",
  "student_name": "Akshata.T.Rathod",
  "background": "CSE",
  "skills": [
    "Java",
    "SQL"
   ],
  "career_goal": "Java Backend Developer",
  "missing_skills": [],
  "recommendation": "Hello Akshata.T.Rathod,

It's great to see your clear career goal of becoming a Java Backend Developer, building on your existing skills in Java and SQL. Your foundation is excellent, and this roadmap will guide you through the specialized skills needed to excel in backend development.

Here is a personalized learning roadmap to help you achieve your goal:

### Personalized Learning Roadmap for Akshata.T.Rathod: Java Backend Developer

This roadmap is designed to build upon your current Java and SQL knowledge, progressively introducing you to the core technologies used in modern Java backend development.


#### 1. Java Collections
- Why it's important: Helps manage data efficiently using lists, sets, and maps.
- Prerequisites: Java Basics
- Duration: 2 Weeks
- Difficulty: Beginner


#### 2. SQL Advanced
- Why it's important: Improves database handling using joins, indexing, and optimization.
- Prerequisites: SQL Basics
- Duration: 3 Weeks
- Difficulty: Intermediate


#### 3. JDBC
- Why it's important: Enables Java applications to interact with databases.
- Prerequisites: Java Collections
- Duration: 2 Weeks
- Difficulty: Intermediate


#### 4. Spring Boot
- Why it's important: Used to build scalable backend applications quickly.
- Prerequisites: JDBC
- Duration: 4 Weeks
- Difficulty: Intermediate


#### 5. REST APIs
- Why it's important: Enables communication between frontend and backend systems.
- Prerequisites: Spring Boot
- Duration: 2 Weeks
- Difficulty: Intermediate


Motivational Tip: Keep practicing consistently. Every concept you learn brings you closer to becoming a strong Java Backend Developer."
}

## 🛠️ Tech Stack

Python

Streamlit

JSON

(Optional) Gemini / GPT API

## ▶️ How to Run

pip install -r requirements.txt

streamlit run app.py

## 📦 Requirements

streamlit

python-dotenv

google-generativeai

## 🔐 Environment Variables

Create a .env file:

GOOGLE_API_KEY=your_api_key_here

## 🚫 .gitignore

.env
__pycache__/
*.pyc
output/

## 💾 Data Storage

Output is saved in output/recommendation.json

Currently overwrites previous output (prototype)

Can be extended to store multiple recommendations

## 🔮 Future Enhancements

Resume upload for skill extraction

Multi-user support

Database integration

Deployment on cloud

## 🎓 Use Case

Students planning career paths

Beginners needing structured roadmap

Skill gap analysis

## 👩‍💻 Author

Akshata T. Rathod
Computer Science Engineering Student

## ⭐ Note

This is a prototype AI agent built for learning and demonstration purposes.
