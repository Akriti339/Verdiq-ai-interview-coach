def calculate_ats_score(resume_text):

    score = 0

    checks = {
        "Education": "education",
        "Skills": "skills",
        "Projects": "projects",
        "Python": "python",
        "Git": "git"
    }

    results = {}

    text = resume_text.lower()

    for key, value in checks.items():

        if value in text:

            score += 20
            results[key] = True

        else:

            results[key] = False

    feedback = []

    if "sql" not in text:
        feedback.append(
            "Add SQL skills or projects."
        )

    if "machine learning" not in text:
        feedback.append(
            "Add Machine Learning skills or projects."
        )

    if "github" not in text:
        feedback.append(
            "Add GitHub profile or projects."
        )

    if "internship" not in text:
        feedback.append(
            "Add internship experience if available."
        )

    if score == 100:
        feedback.append(
            "Excellent resume structure."
        )

    return score, results, feedback