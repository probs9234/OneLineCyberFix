import bcrypt

# --- THE ADVANCED FIX ---
# Why use BCrypt? It includes a salt automatically and is designed to be slow,
# making it resistant to brute-force and rainbow table attacks.

def create_secure_hash(password):
    # Hash a password for the first time
    # (bcrypt handles the salt generation for you)
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

def verify_password(password, hashed_password):
    # Check hashed password. The salt is saved in the hash itself.
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password)

# --- TEST IT OUT ---
if __name__ == "__main__":
    my_password = "SuperSecretPassword123"
    
    print("--- Pro-Level Security ---")
    
    # 1. Create the hash
    hashed = create_secure_hash(my_password)
    print(f"Original Password: {my_password}")
    print(f"Secure Salted Hash: {hashed.decode()}")
    
    # 2. Verify it
    is_correct = verify_password(my_password, hashed)
    print(f"Login Successful: {is_correct}")
    
    # 3. Verify a wrong password
    is_wrong = verify_password("wrong_password", hashed)
    print(f"Login Failed (as expected): {not is_wrong}")
