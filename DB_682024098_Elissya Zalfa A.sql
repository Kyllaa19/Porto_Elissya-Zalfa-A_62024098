-- Drop existing tables to avoid conflict with the old schema
DROP TABLE IF EXISTS profile;
DROP TABLE IF EXISTS skill;
DROP TABLE IF EXISTS experience;
DROP TABLE IF EXISTS project;

-- Profile table (Matches SQLAlchemy Profile class)
CREATE TABLE IF NOT EXISTS profile (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    title VARCHAR(100),
    about TEXT,
    avatar_url VARCHAR(255)
);

-- Skill table (Matches SQLAlchemy Skill class)
CREATE TABLE IF NOT EXISTS skill (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    percentage INT
);

-- Experience table (Matches SQLAlchemy Experience class)
CREATE TABLE IF NOT EXISTS experience (
    id INT AUTO_INCREMENT PRIMARY KEY,
    company VARCHAR(100),
    role VARCHAR(100),
    duration VARCHAR(50),
    description TEXT
);

-- Project table (Matches SQLAlchemy Project class)
CREATE TABLE IF NOT EXISTS project (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    description TEXT,
    image_url VARCHAR(255),
    project_url VARCHAR(255)
);
