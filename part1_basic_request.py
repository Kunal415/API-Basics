"""
Part 1: Basic GET Request
========================
Difficulty: Beginner
"""

import requests

print("=== Basic API Requests ===\n")

# Exercise 1: Fetch post number 5
url_post_5 = "https://jsonplaceholder.typicode.com/posts/5"
response = requests.get(url_post_5)

print("Exercise 1: Fetch Post 5")
print(f"Status Code: {response.status_code}")
print(response.json())
print("-" * 40)

# Exercise 2: Fetch all users
url_users = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url_users)

print("Exercise 2: Fetch All Users")
print(f"Total Users: {len(response.json())}")
print(response.json()[0])  # show first user
print("-" * 40)

# Exercise 3: Fetch non-existing post
url_invalid = "https://jsonplaceholder.typicode.com/posts/999"
response = requests.get(url_invalid)

print("Exercise 3: Fetch Invalid Post")
print(f"Status Code: {response.status_code}")
print("Response:", response.json())
