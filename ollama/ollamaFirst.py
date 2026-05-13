import requests

deepseekModelName = "deepseek-r1:7b"
qwenModelName = "qwen-r1:7b"
headers = {"Content-Type": "application/json"}
data = {"model":deepseekModelName,"prompt":"你是谁?","stream":False}
response = requests.post("http://127.0.0.1:11434/api/generate",json=data, headers=headers)
print(response.json())
print(response.json().get("response",""))