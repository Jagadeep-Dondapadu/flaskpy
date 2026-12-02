
from flask import Flask, jsonify, request

app = Flask(__name__)

# Home API
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to My Flask Application!",
        "status": "Running successfully",
        "version": "1.0"
    })

# About API
@app.route("/about")
def about():
    return jsonify({
        "application": "Flask Python Application",
        "language": "Python",
        "framework": "Flask"
    })

# Addition API
@app.route("/add", methods=["POST"])
def add():
    data = request.get_json()

    num1 = data.get("num1", 0)
    num2 = data.get("num2", 0)

    return jsonify({
        "result": num1 + num2
    })

if __name__ == "__main__":
    app.run(debug=True)
