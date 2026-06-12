from llm import generate_response

def generate_report(
    ats_score,
    matched_skills,
    missing_skills
):

    prompt = f"""
    You are a senior technical recruiter.

    Generate a professional candidate assessment report.

    ATS Score:
    {ats_score}/100

    Matched Skills:
    {list(matched_skills)}

    Missing Skills:
    {list(missing_skills)}

    Important:
    - Base recommendations ONLY on the provided missing skills.
    - Do not recommend unrelated technologies.
    - Do not assume additional missing skills.
    - If ATS Score is above 80, emphasize strengths.
    - Keep recommendations relevant to the candidate's target role.

    Include the following sections:

    1. Executive Summary
    2. Technical Strengths
    3. Skill Gaps
    4. Interview Readiness
    5. Learning Roadmap
    6. Final Recruiter Recommendation

    Rules:
    - Be professional.
    - Be realistic.
    - Do not exaggerate.
    - Use bullet points.
    - Keep the report concise but detailed.
    """

    return generate_response(prompt)