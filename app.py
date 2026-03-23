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
