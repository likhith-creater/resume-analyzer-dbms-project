# resume-analyzer-dbms-project
A DBMS-based Resume Analyzer System built using Python Flask and MySQL. It extracts skills from PDF/DOCX resumes, compares them with job role requirements, calculates skill-matching scores, identifies missing skills, and maintains user resume records.
# 📄 Resume Analyzer System

### DBMS Mini Project | 4th Semester | Information Science & Engineering

A web-based Resume Analyzer System developed using **Python Flask and MySQL** as part of the 4th Semester Database Management Systems (DBMS) project.

The application analyzes uploaded resumes, extracts technical skills, compares them with job role requirements, calculates skill-matching percentages, and identifies missing skills.

## 🚀 Project Overview

Finding whether a resume matches a particular job role can be time-consuming.

This project simplifies the process by automatically extracting skills from resumes and comparing them against predefined job requirements stored in a MySQL database.

## ✨ Key Features

### 1. User Registration & Login
- User registration and authentication.
- Password hashing for secure storage.
- Session-based login management.

### 2. Resume Upload
- Upload resumes in PDF and DOCX formats.
- Secure filename handling.
- Automatic text extraction.

### 3. Skill Extraction
- Extracts technical skills from uploaded resumes.
- Matches extracted skills against database records.
- Supports multiple technical skills.

### 4. Resume Matching
- Compares candidate skills with job requirements.
- Calculates a resume matching percentage.
- Identifies missing technical skills.

### 5. Job Role Selection
Supports predefined job roles:
- Data Analyst
- Web Developer
- Python Developer
- Machine Learning Engineer
- Full Stack Developer
- Java Developer
- Database Administrator

### 6. User Dashboard
- Displays previously uploaded resumes.
- Shows resume analysis results.
- Maintains resume upload history.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS |
| Backend | Python Flask |
| Database | MySQL |
| Database Connectivity | PyMySQL |
| PDF Extraction | pdfplumber |
| DOCX Extraction | python-docx |
| Authentication | Werkzeug |

## 🗄️ Database Design

The project uses MySQL with five main tables.

| Table | Description |
|---|---|
| users | Stores user registration details |
| resumes | Stores uploaded resume information |
| skills | Stores available technical skills |
| user_skills | Maintains user and resume skill relationships |
| job_roles | Stores job roles and required skills |

### Database Relationships

- One user can upload multiple resumes.
- One resume can contain multiple extracted skills.
- Skills are connected to users and resumes through the user_skills table.
- Job roles contain predefined skill requirements.

## 📂 Project Structure

```text
resume-analyzer-dbms-project/
│
├── app.py
├── database.sql
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── upload.html
│   ├── result.html
│   └── dashboard.html
│
└── static/
    └── uploads/
```

*Note: Include the templates and static files from your actual project. The uploaded files did not include these frontend templates.*

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/resume-analyzer-dbms-project.git
```

### Step 2: Navigate to Project

```bash
cd resume-analyzer-dbms-project
```

### Step 3: Create Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure MySQL Database

1. Start MySQL using XAMPP or MySQL Server.
2. Open phpMyAdmin or MySQL Workbench.
3. Import the `database.sql` file.
4. The database and required tables will be created automatically.

### Step 6: Configure Database Connection

Update the database connection settings in `app.py` according to your local MySQL configuration.

### Step 7: Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🎯 Project Objectives

- Understand practical DBMS implementation.
- Implement database connectivity using Python and MySQL.
- Perform CRUD operations.
- Understand primary keys and foreign key relationships.
- Implement secure user authentication.
- Develop a real-world database-driven web application.

## 👨‍💻 Developer

**Likhith R**  
Information Science & Engineering  
4th Semester  
Don Bosco Institute of Technology, Bengaluru

**Project:** Database Management Systems (DBMS)

---

### Learn. Visualize. Develop. Execute.
