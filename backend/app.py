from flask import Flask, jsonify
import socket

app = Flask(__name__)

students = [
    {"id": 1, "name": "Alice Johnson", "course": "Computer Science", "year": 2},
    {"id": 2, "name": "Bob Smith", "course": "Mechanical Engineering", "year": 3},
    {"id": 3, "name": "Carol White", "course": "Electronics", "year": 1},
]

@app.route('/api/students')
def get_students():
    # includes pod hostname so you can visually confirm load balancing across replicas
    return jsonify({"served_by": socket.gethostname(), "students": students})

@app.route('/api/health')
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
