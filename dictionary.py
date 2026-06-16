# Dictionary - Key value pairs
"""dictionary = {"Key": "Value"}
key must be a string
value can be any valid data type

"""
"""table = {"name": "Table 1", "height": "10cm", "width": 25, "color": "red"}

color = table.get("color")
print(color)
name = table["name"]
print(name)"""

"""person = {}
person["name"] = input("Enter your name: ").capitalize()
person["age"] = int(input("Enter your age: " ))
print(person)
print(f"Your name is: {person.get("name")}")
print(f"Your age is: {person.get("age")}")"""

"""
write a Python program that tells the user their grade in a perticular course
1. collect the course code from the user
2. collect the score
3. display the code, score and grade i.e CSC 101 - 65 -B"""

user_course = input("Enter your course code: ").upper()
score = int(input("Enter your score:"))
if score >= 70 and score <= 100:
    print(f"{user_course} {score} A"),
elif score >= 60 and score <= 69:
    print(f"{user_course} {score} B")
elif score >= 50 and score <= 59:
    print(f"{user_course} {score} C")
elif score >= 45 and score <= 49:
    print(f"{user_course} {score} D")
elif score >= 40 and score <= 44:
    print(f"{user_course} {score} E")
elif score >= 0 and score <= 39:
    print(f"{user_course} {score} D")
else:
    print("invalid Number")


"""course_code = input("Enter your course code: ").upper()
score_str = input("Enter your Score: ")


if score_str.isdigit():
    score = int(score_str)
    if score >= 70 and score <= 100:
       print(f"{course_code} - {score} - A")
    elif score >= 60 and score <= 69:
       print(f"{course_code} - {score} - B")
    elif score >= 50 and score <= 59:
       print(f"{course_code} - {score} - C")
    elif score >= 45 and score <= 49:
       print(f"{course_code} - {score} - D")
    elif score >= 40 and score <= 44:
       print(f"{course_code} - {score} - E")
    elif score >= 0 and score <= 39:
       print(f"{course_code} - {score} - F")
    else:
       print("Score only range from 0 - 100")
else:
 print("The score must be a number.......")"""