---------------------------Project-------------------------------
1. create app.py with below code:
---------------------------
from flask import Flask, request, jsonify

app = Flask(__name__)

students = []

@app.route('/')
def home():
    return "DevOps Project Running 🚀"

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/add', methods=['POST'])
def add_student():
    data = request.get_json()
    students.append(data)
    return {"message": "Student added"}, 201

@app.route('/delete/<int:index>', methods=['DELETE'])
def delete_student(index):
    if index < len(students):
        students.pop(index)
        return {"message": "Deleted"}
    return {"error": "Invalid index"}, 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
-------------------

2. create requirment.txt
---------------
flask
---------------

3. install requirments.txt
-------------------------
pip3 install flask
-------------------------
Run Project: 
python3 app.py

open Browser: 
http://localhost:5000


Test API (VERY IMPORTANT)

Add students in List: 

curl -X POST http://localhost:5000/add \
-H "Content-Type: application/json" \
-d '{"name":"Aditya","age":22}'


Check Students is added or not:

curl http://localhost:5000/students

---------------------------Github---------------------------

git init

git add .

git commit -m "Initial commit - Student API"

 git branch -M main
 
 git remote add origin GIT-REPO-URL
 
 git push -u origin main
 
 ---------------------------Docker-------------------------------
 
 First of all 
 1. create a Dockerfile in the folder. 
 
 Copy paste the data in the dockerfile.
 
 
 2. docker build -t student-app .
 
 after this. 
 
 3. we can run the container: 
 docker run -p 5000:5000 student-app
 OR Run in background
 
 docker run -d -p 5000:5000 student-app
 
 Check the running container
 
 docker ps
 
 -----------------Docker Compose lets add database---------------
We will connect Flask → MySQL
 
 
1. lets update the requirment.txt and add
 mysql-connector-python
 
2. lets update our app.py
-----------------------
from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host=os.environ.get("DB_HOST", "localhost"),
    user="root",
    password="root",
    database="students_db"
)

cursor = db.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    age INT
)
""")

@app.route('/')
def home():
    return "DevOps App with DB 🚀"

@app.route('/students', methods=['GET'])
def get_students():
    cursor.execute("SELECT * FROM students")
    result = cursor.fetchall()
    return jsonify(result)

@app.route('/add', methods=['POST'])
def add_student():
    data = request.get_json()
    query = "INSERT INTO students (name, age) VALUES (%s, %s)"
    cursor.execute(query, (data['name'], data['age']))
    db.commit()
    return {"message": "Student added"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
-----------------------

3. Create docker-compose.yml
touch docker-compose.yml

add this code of docker compose file.
-----------------------
version: '3'

services:
  app:
    build: .
    ports:
      - "5000:5000"
    depends_on:
      - db
    environment:
      - DB_HOST=db

  db:
    image: mysql:5.7
    restart: always
    environment:
      MYSQL_ROOT_PASSWORD: root
      MYSQL_DATABASE: students_db
    ports:
      - "3306:3306"
----------------------------------

4. stop everything that is running in
docker ps

docker stop C_ID

5. Run everything at once.
docker-compose up --build

-------------------------------Jenkins---------------------------

1. Add jenkins with Docker. 

i.
docker run -d \
  -p 8080:8080 \
  -p 50000:50000 \
  --name jenkins \
  -v /var/run/docker.sock:/var/run/docker.sock \
  jenkins/jenkins:lts
  
ii.  docker exec -u root -it jenkins bash
iii. apt update
iv. apt install docker.io -y
v. ls -l /var/run/docker.sock
vi. groupadd docker || true
vii. usermod -aG docker jenkins
viii. chmod 666 /var/run/docker.sock
ix. exit
x. docker restart jenkins

2. open jenkins on browser.

    http://localhost:8080
3. check the password with this cmd:

docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword



4. Manage Jenkins → Plugins
install plugins: 
i. docker pipeline
ii. git 
iii. pipeline

5. create a first pipeline: 

i. click: new Item
ii. name: devops-project
iii. select: pipeline
iv. click: okay

6. Add jenkins pipeline code:
------------------
pipeline {
    agent any

    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t student-app .'
            }
        }

        stage('Run Container') {
            steps {
                sh 'docker run -d -p 5002:5000 student-app || true'
            }
        }
    }
}
--------------------

7. run the build. 
see the green output 




