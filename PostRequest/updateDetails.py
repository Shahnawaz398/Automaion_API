import json
import requests

file = open("C:/Users/Shahnawaz/Desktop/datasheet.json", 'r')
json_path = file.read()
json_file = json.loads(json_path)

response = requests.post("https://jsonplaceholder.typicode.com/posts/1", json=json_file)
data = response.json()
print(data)