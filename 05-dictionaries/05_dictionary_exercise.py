students = {"Ana": [8, 7, 9], "Luis": [6, 5, 7], "Sofia": [10, 9, 10]}

# add a new student
students["Alex"] = [9, 7, 5]
print(students)

# Get average for ana
ana_average = sum(students["Ana"]) / len(students["Ana"])
print(ana_average)

# Get average for Alex
alex_average = sum(students["Alex"]) / len(students["Alex"])
print(alex_average)
