from llm import generate_response

def analyze_resume(resume_text):

    prompt = f"""
    You are an experienced technical recruiter.

    Analyze the candidate's resume and provide:

    1. Technical Skills
    2. Projects
    3. Key Strengths
    4. Areas for Improvement

    Rules:
    - Use only information present in the resume.
    - Do not assume missing technologies are weaknesses.
    - Mention only improvements that can be inferred from the resume.
    - Focus on resume quality, project descriptions, impact, clarity, and presentation.
    - Keep feedback constructive.
    - Use bullet points.
    - Be concise.

    Resume:
    {resume_text}
    """

    return generate_response(prompt)