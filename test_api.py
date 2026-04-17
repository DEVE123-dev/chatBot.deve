import requests

# Test the API
url = "http://localhost:8000/chat"

data = {
    "message": "What is the capital of France?",
    "history": []
}

response = requests.post(url, json=data)
print(response.json())
