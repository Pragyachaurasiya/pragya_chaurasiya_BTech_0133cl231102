#quest-Q1. Create a class Employee with: (3 Marks)
# • Private variable __salary = 50000
# • Method increment() fi salary += 10000
# • Method deduct() fi salary -= 5000
# • Method get_salary() fi print salary
# Create 2 objects and call all methods on both.
from abc import ABC, abstractmethod
import json
import os
import requests

# ==========================
# Q1 Employee Class
# ==========================

class Employee:
    def __init__(self):
        self.__salary = 50000

    def increment(self):
        self.__salary += 10000

    def deduct(self):
        self.__salary -= 5000

    def get_salary(self):
        print("Salary:", self.__salary)


print("\n===== Q1 Employee =====")
e1 = Employee()
e2 = Employee()

e1.increment()
e1.deduct()
e1.get_salary()

e2.increment()
e2.increment()
e2.deduct()
e2.get_salary()


