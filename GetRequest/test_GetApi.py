import requests
import json

def test_get_request():
    json = {
        "title": "Practice Post",
        "body": "This is my first API test!",
        "userId": 1
    }
    response = requests.post("https://jsonplaceholder.typicode.com/posts/1",json)
    print(response.text)
    #
    # print("----------")
    # response = requests.get("https://jsonplaceholder.typicode.com/posts")
    # print(response.text)
    #
    # print("----------")
    #
    # jsons= {
    #     "title": "This my testing style",
    #     "body": "This is my first API test!",
    #     "userId": 1
    # }
    #
    # response = requests.put("https://jsonplaceholder.typicode.com/posts/1",jsons)
    # print(response.text)
    #
    # print("----------")
    #
    # response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
    # print(response.text)
    #
    # print("----------")

    # response = requests.post("https://699314668f29113acd3fe669.mockapi.io/employee/data/users")
    # print(response.json())