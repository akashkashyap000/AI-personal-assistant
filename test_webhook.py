import requests

user_message = "Can you tell me about black holes in 3-4 lines"

request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/c10b573d-9bc5-443b-bd39-390c90d84239"

response = requests.post(url, json=request_message)

print(response.status_code)

data = response.json()[0]["output"]
print(data)