SKILLS = [
    "Python",
    "C++",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Git",
    "GitHub",
    "OOP",
    "Docker",
    "AWS",
    "System Design",
    "Java",
    "JavaScript",
    "React",
    "Node.js",
    "Data Structures",
    "Algorithms",

    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Data Analysis",
    "Feature Engineering",
    "Model Evaluation",
    "Data Visualization",
    "TensorFlow",
    "PyTorch",
    "NLP",
    "Streamlit",
    "Flask",
    "Django",
    "Power BI",
    "Tableau"
]
def extract_skills(text):

    found_skills = set()

    text = text.lower()

    for skill in SKILLS:

        if skill.lower() in text:
            found_skills.add(skill)

    # Data Analysis
    if (
        "data analysis" in text or
        "analyzed" in text or
        "analysis" in text or
        "exploratory analysis" in text
    ):
        found_skills.add("Data Analysis")

    # Data Visualization
    if (
        "data visualization" in text or
        "matplotlib" in text or
        "plotly" in text or
        "seaborn" in text or
        "dashboard" in text
    ):
        found_skills.add("Data Visualization")

    return found_skills

def calculate_match(resume_text, jd_text):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(jd_text)

    matched = resume_skills.intersection(jd_skills)

    missing = jd_skills - resume_skills

    if len(jd_skills) == 0:
        score = 0
    else:
        score = round(
            len(matched) / len(jd_skills) * 100,
            2
        )

    return score, matched, missing