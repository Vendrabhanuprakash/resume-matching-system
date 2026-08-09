from flask import Flask, render_template, request, redirect, url_for, session
from matcher import analyze_resume
from youtube_service import search_youtube_courses
app = Flask(__name__)
app.secret_key = "resume-matcher-secret-key"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    resume = request.files.get("resume")
    job_description = request.form.get("job_description")

    if not resume or not job_description:
        return redirect(url_for("index"))

    result = analyze_resume(
        resume,
        job_description
    )

    session["result"] = result

    return redirect(url_for("result"))


@app.route("/result")
def result():

    result = session.get("result")

    if not result:
        return redirect(url_for("index"))

    return render_template(
        "result.html",
        result=result
    )


@app.route("/suggest-courses")
def suggest_courses():

    result = session.get("result")

    if not result:
        return redirect(url_for("index"))

    missing_skills = result.get("missing_skills", [])

    courses = {}

    for skill in missing_skills[:5]:
        courses[skill] = search_youtube_courses(skill)

    return render_template(
        "courses.html",
        missing_skills=missing_skills,
        courses=courses
    )

if __name__ == "__main__":
    app.run(debug=True)