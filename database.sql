CREATE DATABASE IF NOT EXISTS resume_analyzer;
USE resume_analyzer;

CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS resumes (
    resume_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    upload_date DATE NOT NULL,
    score INT DEFAULT 0,
    job_role VARCHAR(100),
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS skills (
    skill_id INT AUTO_INCREMENT PRIMARY KEY,
    skill_name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS user_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    resume_id INT NOT NULL,
    skill_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (resume_id) REFERENCES resumes(resume_id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES skills(skill_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS job_roles (
    role_id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(100) NOT NULL,
    required_skills TEXT NOT NULL
);

INSERT IGNORE INTO skills (skill_name) VALUES
('python'),('java'),('javascript'),('html'),('css'),('sql'),('mysql'),
('mongodb'),('react'),('nodejs'),('flask'),('django'),('machine learning'),
('deep learning'),('data analysis'),('power bi'),('tableau'),('excel'),
('tensorflow'),('keras'),('scikit-learn'),('pandas'),('numpy'),('git'),
('docker'),('aws'),('linux'),('c'),('c++'),('php');

INSERT INTO job_roles (role_name, required_skills) VALUES
('Data Analyst', 'python,sql,excel,power bi,tableau,pandas,numpy,data analysis'),
('Web Developer', 'html,css,javascript,react,nodejs,git,mongodb'),
('Python Developer', 'python,flask,django,git,sql,docker,linux'),
('Machine Learning Engineer', 'python,machine learning,deep learning,tensorflow,keras,scikit-learn,pandas,numpy,sql'),
('Full Stack Developer', 'html,css,javascript,react,nodejs,python,sql,git,mongodb,docker'),
('Java Developer', 'java,sql,git,docker,linux,aws'),
('Database Administrator', 'mysql,sql,mongodb,python,linux,aws');