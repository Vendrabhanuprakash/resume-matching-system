from flask import Flask, render_template, request
from matcher import analyze_resume

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    error = None

    if request.method == "POST":

        resume = request.files.get("resume")
        job_description = request.form.get("job_description")

        if not resume:
            error = "Please upload a resume."

        elif not job_description:
            error = "Please enter a job description."

        else:
            try:
                result = analyze_resume(
                    resume,
                    job_description
                )

            except Exception as e:
                error = str(e)

    return render_template(
        "index.html",
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)