from skill_matcher import calculate_match

resume = """
Python SQL Git Machine Learning
"""

jd = """
Python SQL Docker AWS Git
"""

score, matched, missing = calculate_match(
    resume,
    jd
)

print("Score:", score)
print("Matched:", matched)
print("Missing:", missing)