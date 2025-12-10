import requests

BASE = "http://127.0.0.1:5000/"

data = [{"name": "Test video 1", "views": 100, "likes": 100},
        {"name": "Test video 2", "views": 100, "likes": 100},
        {"name": "Test video 3", "views": 100, "likes": 100}]

# for i in range(len(data)):
#     response = requests.put(
#         BASE + "video/" + str(i), data[i])
#     print(response.json())

# input()
response = requests.get(
    BASE + "video/1")
print(response.json())
