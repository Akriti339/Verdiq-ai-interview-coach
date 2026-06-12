from llm import generate_response

def generate_questions(text):

    prompt = f"""
    Generate exactly 5 interview questions based on the candidate's resume.

    Rules:
    - Mix Technical, Project, HR, and Problem-Solving questions.
    - Keep each question concise (maximum 2-3 lines).
    - Ask questions specific to the candidate's projects and skills.
    - Number the questions from 1 to 5.
    - Do not provide answers.
    - Maintain an interviewer-like tone.

    Resume:
    {text}
    """

    return generate_response(prompt)