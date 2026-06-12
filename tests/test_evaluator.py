from answer_evaluator import evaluate_answer

question = "What is Machine Learning?"

answer = """
Machine Learning is a branch of AI
that helps computers learn from data.
"""

print(
    evaluate_answer(
        question,
        answer
    )
)