from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Connect to the database
DATABASE = 'vulnerable.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    return conn

@app.route('/user', methods=['GET'])
def get_user():
    username = request.args.get('username')
    query = f"SELECT * FROM users WHERE username = '{username}'"  # Vulnerable to SQL Injection
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(query)
    user_data = cursor.fetchone()
    conn.close()

    if user_data:
        return jsonify({'username': user_data[0], 'email': user_data[1]})
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)