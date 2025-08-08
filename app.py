from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# In-memory user store: user_id -> user info dict
users = {
    1: {"name": "Alice", "email": "alice@example.com"},
    2: {"name": "Bob", "email": "bob@example.com"}
}

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

# GET single user by id
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify({user_id: user})
    else:
        abort(404, description="User not found")

# POST - Create a new user
@app.route('/users', methods=['POST'])
def create_user():
    if not request.json or 'name' not in request.json or 'email' not in request.json:
        abort(400, description="Missing name or email")
    
    new_id = max(users.keys()) + 1 if users else 1
    user_data = {
        "name": request.json['name'],
        "email": request.json['email']
    }
    users[new_id] = user_data
    return jsonify({new_id: user_data}), 201

# PUT - Update existing user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = users.get(user_id)
    if not user:
        abort(404, description="User not found")

    data = request.json
    if not data:
        abort(400, description="No input data provided")

    user['name'] = data.get('name', user['name'])
    user['email'] = data.get('email', user['email'])
    users[user_id] = user
    return jsonify({user_id: user})

# DELETE - Delete user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        abort(404, description="User not found")
    users.pop(user_id)
    return jsonify({"message": f"User {user_id} deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True)
