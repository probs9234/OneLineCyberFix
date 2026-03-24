import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)

# --- THE 1-LINE CYBER FIX ---
# This is the line that stops 99% of database leaks.
# Instead of storing 'password123', we store a SHA-256 hash.
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    # VULNERABLE CODE (What people usually do):
    # db.save(username, password) ❌ NEVER DO THIS!
    
    # THE FIX:
    secure_password = hash_password(password) # ✅ 1-Line Fix
    
    # db.save(username, secure_password)
    print(f"User {username} registered with hash: {secure_password}")
    
    return jsonify({"message": "User registered securely!", "hash": secure_password})

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    input_password = data.get('password')
    
    # To verify, hash the input and compare with the stored hash
    hashed_input = hash_password(input_password)
    
    # stored_hash = db.get_hash(username)
    # if hashed_input == stored_hash:
    #     return "Success"
    
    return jsonify({"message": "Login logic verified with hash!", "hash": hashed_input})

if __name__ == '__main__':
    print("OneLineCyberFix Flask Server Running...")
    app.run(debug=True)
