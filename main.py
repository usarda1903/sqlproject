project = {
    "name": "projectsql",
    "description": "status ve skill oluşturma",
    "github_link": "",
    "status": "Geliştirme Aşamasında",  # status tablosundaki bir değer
    "skills": ["Python", "AI", "API"]   # skill tablosundaki birden fazla değer

-- Status tablosu
CREATE TABLE status (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

INSERT INTO status (name) VALUES
("Prototip Oluşturma"),
("Geliştirme Aşamasında"),
("Tamamlanmış"),
("Güncelleme"),
("Terk edilmiş/Desteklenmiyor");


-- Skill tablosu
CREATE TABLE skills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

INSERT INTO skills (name) VALUES
("Python"),
("Discord bot geliştirme"),
("SQL"),
("API"),
("HTML"),
("CSS"),
("FLASK"),
("AI");


-- Proje tablosu
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    description TEXT,
    github_link TEXT,
    status_id INTEGER,
    FOREIGN KEY(status_id) REFERENCES status(id)
);

-- Proje-Skill bağlantı tablosu (Bir projede birden fazla beceri olabilir)
CREATE TABLE project_skills (
    project_id INTEGER,
    skill_id INTEGER,
    FOREIGN KEY(project_id) REFERENCES projects(id),
    FOREIGN KEY(skill_id) REFERENCES skills(id)
);
