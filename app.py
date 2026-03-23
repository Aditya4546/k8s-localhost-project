from flask import Flask, request, jsonify
import mysql.connector
import time
import os

app = Flask(__name__)

# Database connection
def connect_db():
    while True:
        try:
            db = mysql.connector.connect(
                host=os.environ.get("DB_HOST", "db"),
                user="root",
                password="root",
                database="students_db"
            )
            print("✅ Connected to MySQL")
            return db
        except Exception as e:
            print("⏳ Waiting for MySQL...", e)
            time.sleep(5)
db = connect_db()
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

-------------------------------Jenkins---------------------------

1. Add jenkins with Docker. 

docker run -d \
  -p 8080:8080 \
  -p 50000:50000 \
  --name jenkins \
  jenkins/jenkins:lts
  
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


