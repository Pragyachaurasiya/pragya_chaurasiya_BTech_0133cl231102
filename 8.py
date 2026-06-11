# ==========================
# Q8 JSON Student Database
# ==========================
# Q8. Create a Student Database using JSON: (3 Marks)
# • Create list of 3 students (name, age, city, marks)
# • Save to 'students.json'
# • Read the file and print only st

import json

students = [
    {"name": "Rahul", "age": 20, "city": "Delhi", "marks": 85},
    {"name": "Priya", "age": 21, "city": "Bhopal", "marks": 70},
    {"name": "Sneha", "age": 22, "city": "Indore", "marks": 90}
]

try:

    with open("students.json", "w") as f:
        json.dump(students, f, indent=4)

    with open("students.json", "r") as f:
        data = json.load(f)

        for student in data:
            if student["marks"] > 75:
                print(student)

except FileNotFoundError:
    print("File Not Found")