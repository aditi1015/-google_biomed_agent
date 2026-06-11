import os
from google import genai
from google.genai import types

# Define your key explicitly right here to test it directly
TEST_KEY = "AIzaSyAQ.Ab8RN6IKYBTRCJHFvYQL1bO1dmVje4ZQPJjHel8pAj7nBHJDew"

print("🔍 Testing your API key directly against Google's servers...")

try:
    # Force the client to use this exact key string
    client = genai.Client(api_key=TEST_KEY)
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents='Respond with the word: Connected!',
    )
    print(f"\n✅ SUCCESS! Server Response: {response.text}")
    
except Exception as e:
    print("\n❌ GOOGLE REJECTED THIS KEY.")
    print(f"Error Details: {e}")