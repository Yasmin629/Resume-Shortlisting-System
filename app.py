from flask import Flask, render_template, request
import os

from ai_engine import (
    extract_text,
    calculate_similarity,
    extract_name,
    extract_email,
    extract_phone,
    extract_skills,
    generate_suggestion,
    LEARNING_LINKS
)

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/features")
def features():
    return render_template("features.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/learning")
def learning():

    courses = [

        {
            "skill":"Python",
            "link":"https://www.youtube.com/results?search_query=python+full+course"
        },

        {
            "skill":"Machine Learning",
            "link":"https://www.youtube.com/results?search_query=machine+learning+course"
        },

        {
            "skill":"SQL",
            "link":"https://www.youtube.com/results?search_query=sql+tutorial"
        },

        {
            "skill":"Flask",
            "link":"https://www.youtube.com/results?search_query=flask+course"
        },

        {
            "skill":"HTML CSS",
            "link":"https://www.youtube.com/results?search_query=html+css+course"
        },

        {
            "skill":"JavaScript",
            "link":"https://www.youtube.com/results?search_query=javascript+course"
        }

    ]

    return render_template(
        "learning.html",
        courses=courses
    )


@app.route("/interview/<int:id>")
def interview(id):

    questions = [
        "Tell me about yourself.",
        "Explain Object-Oriented Programming.",
        "What is Machine Learning?",
        "Difference between SQL and NoSQL?",
        "Explain Python decorators.",
        "What is Flask?",
        "Explain REST API.",
        "Difference between List and Tuple.",
        "Explain DBMS normalization.",
        "Why should we hire you?"
    ]

    return render_template(
        "interview.html",
        questions=questions,
        candidate_id=id
    )

@app.route("/submit_interview", methods=["POST"])
def submit_interview():

    answers = request.form.to_dict()

    score = 0

    for ans in answers.values():
        if len(ans.strip()) > 15:
            score += 10

    return render_template(
        "interview_result.html",
        score=score
    )


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/upload", methods=["POST"])
def upload():

    job_description = request.form["job_description"]

    resumes = request.files.getlist("resumes")

    results = []

    for resume in resumes:

        # Save Resume
        path = os.path.join(app.config["UPLOAD_FOLDER"], resume.filename)
        resume.save(path)

        # Extract Resume Text
        text = extract_text(path)

        # Extract Candidate Details
        name = extract_name(text)
        email = extract_email(text)
        phone = extract_phone(text)
        skills = extract_skills(text)

        # AI Score
        score, matched_skills, job_skills = calculate_similarity(job_description, text)

        # Missing Skills
        missing_skills = []

        for skill in job_skills:
            if skill not in matched_skills:
                missing_skills.append(skill)

        # Status
        total_skills = len(job_skills)
        matched_count = len(matched_skills)

        if total_skills > 0:
            skill_match = (matched_count / total_skills) * 100
        else:
            skill_match = 0

        if skill_match >= 60:
            status = "Selected"
        elif skill_match >= 40:
            status = "Waiting"
        else:
            status = "Rejected"    


        # Suggestion
        suggestion = generate_suggestion(score)

        # Learning Links
        learning = []

        if status == "Rejected":

            for skill in missing_skills:

                if skill in LEARNING_LINKS:

                    learning.append({
                        "skill": skill,
                        "link": LEARNING_LINKS[skill]
                    })

        results.append({

            "name": name,

            "email": email,

            "phone": phone,

            "skills": ", ".join(skills),

            "matched_skills": ", ".join(matched_skills),

            "missing_skills": ", ".join(missing_skills),

            "score": round(skill_match, 2),

            "status": status,

            "suggestion": suggestion,

            "learning": learning

        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return render_template("results.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)
