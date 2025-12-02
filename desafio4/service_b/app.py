from flask import Flask
import requests
import os

app = Flask(__name__)

SERVICE_A_URL = os.getenv('SERVICE_A_URL', 'http://service-a:5001/users')

@app.route('/')
def consume_users():
    try:
        response = requests.get(SERVICE_A_URL)
        users = response.json()
        
        formatted_output = "<h1>User Report</h1><ul>"
        for user in users:
            status_color = "green" if user['status'] == 'active' else "red"
            formatted_output += f"<li><span style='color:{status_color}'>{user['name']}</span> is currently {user['status']}</li>"
        formatted_output += "</ul>"
        
        return formatted_output
    except Exception as e:
        return f"Error communicating with Service A: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
