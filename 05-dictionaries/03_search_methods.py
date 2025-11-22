user: dict = {
    "username": "linux_fan",
    "id": 4096,
    "is_admin": True,
    "skills": ["Go", "Python", "Bash"],
}

# list all the existing keys in the dictionary
print(user.keys())

# list all the values existing in the dictionary
print(user.values())

# best practice use .get('key') if not found returns None
print(user.get("country"))

# in check method to search keys
print("Alexander" in user.values())
print("linux_fan" in user.values())

# .items() returns a representation of the key values as a list
print(user.items())
