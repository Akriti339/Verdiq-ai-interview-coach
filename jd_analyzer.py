from llm import generate_response

def analyze_jd(
    resume_text,
    jd_text,
    score,
    matched,
    missing
):

    prompt = f"""
    You are an experienced recruiter.

    Compare the candidate's resume with the job description.

    IMPORTANT:
    - The calculated match score is {score}%.
    - Matching skills are: {', '.join(matched)}
    - Missing skills are: {', '.join(missing)}
    - Do NOT generate a different score.
    - Use the provided score and skills.

    Return:

    1. Match Score
    2. Matching Skills
    3. Missing Skills
    4. Recommendations

    Rules:
    - Do not treat preferred skills as mandatory.
    - Be fair for internship candidates.
    - Focus on strengths and growth potential.

    Resume:
    {resume_text}

    Job Description:
    {jd_text}
    """

    return generate_response(prompt)