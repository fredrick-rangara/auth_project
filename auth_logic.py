from flask_bcrypt import Bcrypt

# We initialize bcrypt without an app first
bcrypt = Bcrypt()

# Mock Database
users_db = {}

def create_user(username, password):
    if username in users_db:
        return {"error": "User already exists"}, 400
    
    # Hash the password with a salt automatically
    hashed = bcrypt.generate_password_hash(password).decode('utf-8')
    users_db[username] = hashed
    return {"message": "Signup successful"}, 201

def verify_user(username, password):
    stored_hash = users_db.get(username)
    if not stored_hash:
        return {"error": "User not found"}, 404
    
    # Securely check the password
    if bcrypt.check_password_hash(stored_hash, password):
        return {"message": "Login successful"}, 200
    else:
        return {"error": "Invalid password"}, 401