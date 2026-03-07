import json

import requests
import jsonpath
import pytest

def test_data_driven():
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    file = open("C:/Users/Shahnawaz/PycharmProjects/API_Automation/testData/data4File.json")
    json_request = json.loads(file.read())
    response = requests.post(api_url,json_request)
    print(response.status_code)


