from flask import Flask, render_template, request, redirect, url_for, session, flash
import pymysql
import pdfplumber
import docx
import os
import re
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date

app = Flask(__name__)
app.secret_key = "resume_analyzer_secret_2024"

UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"pdf", "docx"}
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="resume_analyzer",
        cursorclass=pymysql.cursors.DictCursor
    )

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(filepath):
    text = ""
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.lower()

def extract_text_from_docx(filepath):
    doc = docx.Document(filepath)
    text = " ".join([para.text for para in doc.paragraphs])
    return text.lower()

def extract_skills(resume_text, all_skills):
    found = []
    for skill in all_skills:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, resume_text):
            found.append(skill)
    return found

def calculate_score(found_skills, required_skills_list):
    if not required_skills_list:
        return 0
    matched = [s for s in required_skills_list if s in found_skills]
    return int((len(matched) / len(required_skills_list)) * 100)

def get_missing_skills(found_skills, required_skills_list):
    return [s for s in required_skills_list if s not in found_skills]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name     = request.form["name"].strip()
        email    = request.form["email"].strip()
        password = request.form["password"]
        if not name or not email or not password:
            flash("All fields are required.", "danger")
            return redirect(url_for("register"))
        hashed = generate_password_hash(password)
        db = get_db()
        try:
            with db.cursor() as cur:
                cur.execute("SELECT user_id FROM users WHERE email=%s", (email,))
                if cur.fetchone():
                    flash("Email already registered.", "warning")
                    return redirect(url_for("register"))
                cur.execute(
                    "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                    (name, email, hashed)
                )
                db.commit()
            flash("Registration successful! Please login.", "success")
            return redirect(url_for("login"))
        finally:
            db.close()
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email    = request.form["email"].strip()
        password = request.form["password"]
        db = get_db()
        try:
            with db.cursor() as cur:
                cur.execute("SELECT * FROM users WHERE email=%s", (email,))
                user = cur.fetchone()
            if user and check_password_hash(user["password"], password):
                session["user_id"] = user["user_id"]
                session["name"]    = user["name"]
                flash(f"Welcome back, {user['name']}!", "success")
                return redirect(url_for("upload"))
            else:
                flash("Invalid email or password.", "danger")
        finally:
            db.close()
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "info")
    return redirect(url_for("index"))

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if "user_id" not in session:
        flash("Please login first.", "warning")
        return redirect(url_for("login"))
    db = get_db()
    try:
        with db.cursor() as cur:
            cur.execute("SELECT * FROM job_roles")
            job_roles = cur.fetchall()
    finally:
        db.close()
    if request.method == "POST":
        file    = request.files.get("resume")
        role_id = request.form.get("job_role")
        if not file or file.filename == "":
            flash("Please select a resume file.", "danger")
            return redirect(url_for("upload"))
        if not allowed_file(file.filename):
            flash("Only PDF and DOCX files are allowed.", "danger")
            return redirect(url_for("upload"))
        if not role_id:
            flash("Please select a job role.", "danger")
            return redirect(url_for("upload"))
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)
        ext = filename.rsplit(".", 1)[1].lower()
        if ext == "pdf":
            resume_text = extract_text_from_pdf(filepath)
        else:
            resume_text = extract_text_from_docx(filepath)
        db = get_db()
        try:
            with db.cursor() as cur:
                cur.execute("SELECT * FROM skills")
                all_skills_rows = cur.fetchall()
                all_skills = [r["skill_name"] for r in all_skills_rows]
                cur.execute("SELECT * FROM job_roles WHERE role_id=%s", (role_id,))
                role = cur.fetchone()
            required_skills = [s.strip() for s in role["required_skills"].split(",")]
            found_skills    = extract_skills(resume_text, all_skills)
            score           = calculate_score(found_skills, required_skills)
            missing_skills  = get_missing_skills(found_skills, required_skills)
            with db.cursor() as cur:
                cur.execute(
                    "INSERT INTO resumes (user_id, file_name, upload_date, score, job_role) VALUES (%s,%s,%s,%s,%s)",
                    (session["user_id"], filename, date.today(), score, role["role_name"])
                )
                db.commit()
                resume_id = cur.lastrowid
                for skill_name in found_skills:
                    cur.execute("SELECT skill_id FROM skills WHERE skill_name=%s", (skill_name,))
                    skill_row = cur.fetchone()
                    if skill_row:
                        cur.execute(
                            "INSERT INTO user_skills (user_id, resume_id, skill_id) VALUES (%s,%s,%s)",
                            (session["user_id"], resume_id, skill_row["skill_id"])
                        )
                db.commit()
            session["result"] = {
                "score": score,
                "found_skills": found_skills,
                "missing_skills": missing_skills,
                "role": role["role_name"],
                "filename": filename
            }
            return redirect(url_for("result"))
        finally:
            db.close()
    return render_template("upload.html", job_roles=job_roles)

@app.route("/result")
def result():
    if "user_id" not in session:
        return redirect(url_for("login"))
    result_data = session.get("result")
    if not result_data:
        return redirect(url_for("upload"))
    return render_template("result.html", result=result_data)

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    db = get_db()
    try:
        with db.cursor() as cur:
            cur.execute(
                "SELECT * FROM resumes WHERE user_id=%s ORDER BY upload_date DESC",
                (session["user_id"],)
            )
            resumes = cur.fetchall()
    finally:
        db.close()
    return render_template("dashboard.html", resumes=resumes)

if __name__ == "__main__":
    app.run(debug=True)