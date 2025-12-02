import requests
import time
import os

SERVER_URL = os.getenv("SERVER_URL", "http://server-container:8080")

print(f"Starting Client... Target: {SERVER_URL}")

while True:
    try:
        response = requests.get(SERVER_URL)
        print(f"Response from server: {response.text}")
    except Exception as e:
        print(f"Error connecting to server: {e}")
    
    time.sleep(5)
