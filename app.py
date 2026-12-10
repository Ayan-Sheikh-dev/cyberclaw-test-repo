"""Simple test application with intentional security issues for Semgrep testing."""
import os
import subprocess
import sqlite3
from flask import Flask, request

app = Flask(__name__)

# SECURITY ISSUE: Hardcoded secret
SECRET_KEY = "super-secret-key-12345"

# SECURITY ISSUE: SQL Injection vulnerability
@app.route('/user/<user_id>')
def get_user(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return str(user)

# SECURITY ISSUE: Command injection
@app.route('/execute')
def execute_command():
    cmd = request.args.get('cmd')
    # Command injection vulnerability
    result = subprocess.run(cmd, shell=True, capture_output=True)
    return result.stdout.decode()

# SECURITY ISSUE: Insecure use of eval
@app.route('/eval')
def evaluate():
    expression = request.args.get('expr')
    # Dangerous use of eval
    result = eval(expression)
    return str(result)

# SECURITY ISSUE: Weak hash function
def hash_password(password):
    # Weak hash - should use bcrypt/argon2
    return password.encode().hex()

if __name__ == '__main__':
    app.run(debug=True)