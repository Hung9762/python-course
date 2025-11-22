user: dict = {
    "username": "linux_fan",
    "id": 4096,
    "is_admin": True,
    "skills": ["Go", "Python", "Bash"],
}

# copy - copies the dictionary
user_copy: dict = user.copy()
# change is_admin value to false
user_copy["is_admin"] = False
print(user_copy)

# .pop() delete a key,value pair
user_copy.pop("id")
# user_copy.pop("country")
print(user_copy)

# .popitem() delete the latest element LIFO - last in first out
user_copy["id"] = 4096
user_copy["country"] = "Guatemala"
print(user_copy)
print(user_copy.popitem())
print(user_copy)

# update a value
user_copy.update({"username": "omarchy_fan"})
print(user_copy)

# append
user_copy.setdefault("distro", []).append("Omarchy")
user_copy["distro"] = "Omarchy"
print(user_copy)
