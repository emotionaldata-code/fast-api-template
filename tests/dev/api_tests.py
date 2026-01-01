import requests
import uuid
import sys
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")

def run_tests():
    email = f"test_{uuid.uuid4()}@example.com"
    password = "password123"

    session = requests.Session()

    # 1. Register
    print(f"Registering user: {email}")
    register_url = f"{BASE_URL}/auth/register"
    try:
        resp = session.post(register_url, json={"email": email, "password": password})
        if resp.status_code != 200:
            print(f"Registration failed: {resp.status_code} - {resp.text}")
            sys.exit(1)
        print("Registration successful")
    except requests.exceptions.RequestException as e:
        print(f"Registration request failed: {e}")
        sys.exit(1)

    # 2. Login
    print("Logging in...")
    login_url = f"{BASE_URL}/auth/login"
    try:
        resp = session.post(login_url, json={"email": email, "password": password})
        if resp.status_code != 200:
            print(f"Login failed: {resp.status_code} - {resp.text}")
            sys.exit(1)
        print("Login successful")
    except requests.exceptions.RequestException as e:
        print(f"Login request failed: {e}")
        sys.exit(1)
    
    # Debug: print cookies
    print("Cookies received:", session.cookies.get_dict())

    # 3. Get Me
    print("Getting current user data...")
    me_url = f"{BASE_URL}/auth/me"
    try:
        resp = session.get(me_url)
        if resp.status_code != 200:
            print(f"Get Me failed: {resp.status_code} - {resp.text}")
            sys.exit(1)
        
        user_data = resp.json()
        if user_data["email"] != email:
            print(f"Email mismatch: expected {email}, got {user_data['email']}")
            sys.exit(1)
        
        print(f"User data verified: {user_data}")
        print("All tests passed!")

    except requests.exceptions.RequestException as e:
        print(f"Get Me request failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_tests()
