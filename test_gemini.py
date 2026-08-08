from gemini_services import match_resume

resume = """
Python developer with experience in Flask, Django,
SQL, HTML, CSS and machine learning.
"""

job = """
We are looking for a Python developer with Flask,
SQL, REST APIs and machine learning experience.
"""

print(match_resume(resume, job))