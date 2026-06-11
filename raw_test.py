import requests

API_KEY = "AQ.Ab8RN6IKYBTRCJHFvYQL1bO1dmVje4ZQPJjHel8pAj7nBHJDew"
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

headers = {'Content-Type': 'application/json'}
payload = {"contents": [{"parts":[{"text": "Say: Connected!"}]}]}

print("📡 Sending a raw HTTP request to bypass the python library...")
response = requests.post(url, headers=headers, json=payload)

print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.text}")