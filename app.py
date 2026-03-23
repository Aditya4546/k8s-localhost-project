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
