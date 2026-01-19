"""
Part 2: Status Codes and JSON Parsing
"""

import requests

# Exercise 1: Fetch user ID 5 and print phone number
url = "https://jsonplaceholder.typicode.com/users/5"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("User 5 Phone:", data["phone"])
else:
    print("User not found")

print("-" * 40)

# Exercise 2: Check resource existence
url = "https://jsonplaceholder.typicode.com/posts/9999"
response = requests.get(url)

if response.status_code == 200:
    print(response.json())
else:
    print("Resource not found!")

print("-" * 40)

# Exercise 3: Count comments on post ID 1
url = "https://jsonplaceholder.typicode.com/posts/1/comments"
response = requests.get(url)

comments = response.json()
print(f"Post 1 has {len(comments)} comments")
