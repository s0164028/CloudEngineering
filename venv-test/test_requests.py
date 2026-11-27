import requests

response = requests.get("https://www.google.com")
print(f"Status Code: {response.status_code}")
print(f"Response Headers:\n{response.headers}")
