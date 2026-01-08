from flask import Flask, request, jsonify
from auth_logic import create_user, verify_user, bcrypt

app = Flask(__name__)
bcrypt.init_app(app) # Connect bcrypt to our app

@app.route('/signup', methods=['POST'])
def signup_route():
    data = request.json
    result, status = create_user(data['username'], data['password'])
    return jsonify(result), status

@app.route('/login', methods=['POST'])
def login_route():
    data = request.json
    result, status = verify_user(data['username'], data['password'])
    return jsonify(result), status

if __name__ == "__main__":
    app.run(debug=True)