# ==========================
# Q5 Login System
# ==========================
# Q5. Create a Login System: (4 Marks)
# • Private variable __password = 'python@123'
# • Private variable __attempts = 3
# • Method login(password):
# fi Wrong password: attempts -= 1, show remaining
# fi If attempts == 0: raise AccountLockedError
class AccountLockedError(Exception):
    pass


class LoginSystem:

    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, password):

        if password == self.__password:
            print("Login Successful!")

        else:
            self.__attempts -= 1
            print("Wrong Password")
            print("Remaining Attempts:", self.__attempts)

            if self.__attempts == 0:
                raise AccountLockedError("Account Locked")


print("\n===== Q5 Login System =====")

obj = LoginSystem()

try:
    obj.login("abc")
    obj.login("xyz")
    obj.login("123")

except AccountLockedError as e:
    print(e)

finally:
    print("Login Process Finished")