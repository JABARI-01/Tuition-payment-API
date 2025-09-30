import requests

API_URL = "http://localhost:8000/fees/deposit"
API_KEY = "super-secret-bank-key"

payload = {
    "student_id": "101",
    "amount": 2500
}

headers = {
    "access-token": API_KEY
}

res = requests.post(API_URL, json=payload, headers=headers)
print("Status Code:", res.status_code)
print("Response:", res.json())
