🎓 Student Management System

A simple web application to manage student records, built with Flask and MySQL, containerised with Docker Compose and deployed on AWS EC2.

✨ Features
Add a new student (roll number, name, course)
View all students, sorted by roll number
Update a student by submitting the same roll number again
Delete a student
Data kept in a Docker volume, so it survives container restarts
🛠️ Tech Stack
Layer	Technology
Backend	Python 3.12, Flask, Flask-SQLAlchemy
Database	MySQL 8.4
Web server	Gunicorn
Containers	Docker, Docker Compose
Cloud	AWS EC2 (Ubuntu 24.04)
🏗️ Architecture
Browser ──HTTP :80──> AWS EC2
                       └── Docker Compose
                            ├── web: Flask + Gunicorn (:5000)
                            └── db:  MySQL 8.4 ──> volume "dbdata"
📁 Project Structure
.
├── app.py               # Application code and page template
├── requirements.txt     # Python dependencies
├── Dockerfile           # Image for the web app
├── docker-compose.yml   # Runs the web and database containers
└── .gitignore           # Keeps .env out of Git
🚀 Getting Started
Prerequisites
Docker with the Compose plugin
Git

On Ubuntu:

bash
sudo apt update
sudo apt install -y git docker.io docker-compose-v2
Run the app
bash
git clone https://github.com/Pranajit04/student-management-system.git
cd student-management-system
echo "DB_PASSWORD=$(openssl rand -hex 12)" > .env
sudo docker compose up -d --build

Open http://localhost, or http://<EC2-PUBLIC-IP> on a server.

Useful commands
bash
sudo docker compose ps        # check container status
sudo docker compose logs web  # view application logs
sudo docker compose restart   # restart the containers
sudo docker compose down      # stop the app (data is kept)
☁️ Deploying on AWS EC2
Launch an Ubuntu 24.04 instance (2 GB RAM recommended).
In the security group, allow SSH (22) and HTTP (80) from your IP only.
Connect using SSH or PuTTY.
Follow the steps under Getting Started.
⚠️ Limitations

This is a learning project. It has no login, CSRF protection or HTTPS, and it connects to MySQL as the root user. Do not expose it publicly or store real student data in it.

🔮 Future Improvements
User login and roles
HTTPS and CSRF protection
Search and a better interface
Amazon RDS for the database
Automated deployment with GitHub Actions
👤 Author

Pranajit04
Final Output of Dockerized based student Management system using AWS 
<img width="1852" height="1015" alt="Screenshot 2026-11-30 232216" src="https://github.com/user-attachments/assets/b7f562e4-3025-43d9-91d4-c2cbbcd5cfb6" />
