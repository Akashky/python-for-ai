import requests

response = requests.get("https://api.github.com")

if response.status_code == 200:
    print("Request was successful!")
    print("Response JSON:", response.json())

