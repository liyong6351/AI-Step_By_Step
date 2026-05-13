import requests

api_key = "app-QRotMjDj9WZ8mHFAXZs73sBw"
deepseekModelName = "deepseek-r1:7b"
qwenModelName = "qwen-r1:7b"
headers = {"Content-Type": "application/json","Authorization": "Bearer "+ api_key}
data = {"inputs": {},"user": "abc-123","query":"你是谁?", "response_mode": "blocking"}
response = requests.post("http://localhost/v1/chat-messages",json=data, headers=headers)
print(response.json())
print(response.json().get("answer",""))