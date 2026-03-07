import json

import requests
import jsonpath
import pytest


headerdata = {'t1': 'shahnawaz'}
response =  requests.get("https://jsonplaceholder.typicode.com/posts/1", headers=headerdata)
print(response.text)
print(response)
data = response.json()
print(data)
id = data["id"]
print(id)

headers = response.headers
print(headers)




