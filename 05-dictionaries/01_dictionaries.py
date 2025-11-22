# Declare a dictionary (key,value)
dictionary: dict = {
    "firstName": "Alexander",
    "lastName": "Hung",
    "country": "Guatemala",
}

# display dictionary
print(dictionary)

# get element by key, best practice
print(dictionary.get("firstName"))
print(dictionary.get("zipCode"))
