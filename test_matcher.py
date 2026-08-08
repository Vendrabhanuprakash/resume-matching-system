from matcher import analyze_resume


job_description = """
We are looking for a Python Full Stack Developer.

Requirements:
- Python
- Django or Flask
- REST APIs
- SQL
- HTML
- CSS
- JavaScript
- Git
- Machine Learning is a plus
"""


with open(r"C:\Users\vendr\Downloads\HACK TO SKILLS\resume-matching-system\ct20.pdf", "rb") as file:

    result = analyze_resume(
        file,
        job_description
    )


print("Score:", result["score"])

print("\nMatching Skills:")
for skill in result["matching_skills"]:
    print("-", skill)

print("\nMissing Skills:")
for skill in result["missing_skills"]:
    print("-", skill)

print("\nRelevant Experience:")
for experience in result["relevant_experience"]:
    print("-", experience)

print("\nExplanation:")
print(result["explanation"])