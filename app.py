from flask import Flask, request, jsonify
from database import create_table
from models import add_user, get_all_users, get_user, update_user, delete_user

app = Flask(__name__)
create_table()

@app.route("/")
def home():
    return jsonify({"message": "Flask API is running"})

@app.route("/users", methods=["GET"])
def users_list():
    return jsonify(get_all_users())

@app.route("/users/<int:user_id>", methods=["GET"])
def user_detail(user_id):
    user = get_user(user_id)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Invalid input"}), 400

    add_user(data["name"], data["email"])
    return jsonify({"message": "User added successfully"}), 201

@app.route("/users/<int:user_id>", methods=["PUT"])
def edit_user(user_id):
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Invalid input"}), 400

    if not get_user(user_id):
        return jsonify({"error": "User not found"}), 404

    update_user(user_id, data["name"], data["email"])
    return jsonify({"message": "User updated successfully"})

@app.route("/users/<int:user_id>", methods=["DELETE"])
def remove_user(user_id):
    if not get_user(user_id):
        return jsonify({"error": "User not found"}), 404

    delete_user(user_id)
    return jsonify({"message": "User deleted successfully"})

if __name__ == "__main__":
    app.run(debug=True)
