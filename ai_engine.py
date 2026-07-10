import re
import pdfplumber
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# List of skills to search in resumes
SKILLS = [
    "python", "java", "c", "c++", "html", "css", "javascript",
    "flask", "django", "sql", "mysql", "mongodb",
    "machine learning", "deep learning", "data analysis",
    "git", "github"
]

# Read text from PDF
def extract_text(path):

    text = ""

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# Extract Email
def extract_email(text):

    emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)

    if emails:
        return emails[0]

    return "Not Found"


# Extract Phone Number
def extract_phone(text):

    phones = re.findall(r'\b\d{10}\b', text)

    if phones:
        return phones[0]

    return "Not Found"


# Extract Candidate Name
def extract_name(text):

    lines = text.strip().split("\n")

    if len(lines) > 0:
        return lines[0]

    return "Unknown"


# Extract Skills
def extract_skills(text):

    found = []

    lower_text = text.lower()

    for skill in SKILLS:

        if skill.lower() in lower_text:
            found.append(skill.title())

    return found


# Calculate Resume Match Percentage
def calculate_similarity(job_description, resume_text):

    # ---------- TF-IDF Score ----------
    tfidf = TfidfVectorizer()

    vectors = tfidf.fit_transform([job_description.lower(), resume_text.lower()])

    tfidf_score = cosine_similarity(vectors)[0][1] * 100


    # ---------- Skill Match Score ----------
    job_skills = extract_skills(job_description)

    resume_skills = extract_skills(resume_text)

    matched = list(set(job_skills) & set(resume_skills))

    if len(job_skills) > 0:
        skill_score = (len(matched) / len(job_skills)) * 100
    else:
        skill_score = 0


    # ---------- Final Score ----------
    final_score = (0.4 * tfidf_score) + (0.6 * skill_score)

    return round(final_score, 2), matched, job_skills

def get_missing_skills(job_skills, matched_skills):

    missing = []

    for skill in job_skills:

        if skill not in matched_skills:

            missing.append(skill)

    return missing
# Generate AI Suggestion
def generate_suggestion(score):

    if score >= 90:
        return "Excellent Candidate"

    elif score >= 75:
        return "Good Match"

    elif score >= 50:
        return "Average Candidate"

    else:
        return "Need Skill Improvement"


# Learning Links
LEARNING_LINKS = {

    "Python": "https://www.youtube.com/results?search_query=Python+Tutorial",

    "C": "https://www.youtube.com/results?search_query=C+Programming",

    "C++": "https://www.youtube.com/results?search_query=C%2B%2B+Programming",

    "Java": "https://www.youtube.com/results?search_query=Java+Tutorial",

    "SQL": "https://www.youtube.com/results?search_query=SQL+Tutorial",

    "Flask": "https://www.youtube.com/results?search_query=Flask+Tutorial",

    "Git": "https://www.youtube.com/results?search_query=Git+GitHub"

}