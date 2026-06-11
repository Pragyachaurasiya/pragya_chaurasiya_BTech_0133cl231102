# ==========================
# Q7 Employee File System
# ==========================
# Q7. Create an Employee File System: (3 Marks)
# • Create 'employees.txt' with 3 employees
# • Read the file and print
# • Append 2 more employees
# • Read updated file
# • Delete the file and verify using os.path.exists()
import os


with open("employees.txt", "w") as f:
    f.write("Rahul\n")
    f.write("Priya\n")
    f.write("Rohan\n")

with open("employees.txt", "r") as f:
    print(f.read())

with open("employees.txt", "a") as f:
    f.write("Sneha\n")
    f.write("Amit\n")

with open("employees.txt", "r") as f:
    print(f.read())

os.remove("employees.txt")

if not os.path.exists("employees.txt"):
    print("File Deleted Successfully")