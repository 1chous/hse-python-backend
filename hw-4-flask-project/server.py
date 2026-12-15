from dotenv import dotenv_values
from flask import Flask, jsonify, request

from controllers import operation

app = Flask(__name__)

def get_port() -> int:
    config = dotenv_values(".env")
    port = config.get("PORT")
    if port is None:
        raise ValueError("Укажите PORT в локальном файле .env")
    return int(port)

@app.route("/")
def server_info():
    return "My server"

@app.route("/author")
def author():
    author_info = {
        "name": "Ivan",
        "course": 2,
        "age": 19,
    }
    return jsonify(author_info)

@app.route("/sum")
def calculate_sum():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    return jsonify({"sum": operation(a, b)})

if __name__ == "__main__":
    app.run(debug=True, port=get_port())
