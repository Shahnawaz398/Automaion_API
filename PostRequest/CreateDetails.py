import json

import requests
import jsonpath
import pytest



file = open("C:/Users/Shahnawaz/Desktop/datasheet.json", 'r')
data = file.read()
json_file= json.loads(data)
file.close()

response =  requests.post("https://jsonplaceholder.typicode.com/posts", json=json_file)
print(response)
data1 = response.json()
print(data1)
# values = data[0]["bookingid"]
# print(values)
# for i in data:
#     print(i["bookingid"])




