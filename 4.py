# Q4. Create class AgeVerification: (4 Marks)
# • Method set_age(age):
# fi If age < 0 : raise ValueError
# fi If age < 18 : raise custom UnderAgeError
# fi If age > 100 : raise custom InvalidAgeError
# fi Else : print 'Valid age!'
# Handle all exceptions with finally block.

class UnderAgeError(Exception):
    pass


class InvalidAgeError(Exception):
    pass


class AgeVerification:

    def set_age(self, age):

        if age < 0:
            raise ValueError("Age cannot be negative")

        elif age < 18:
            raise UnderAgeError("Under Age")

        elif age > 100:
            raise InvalidAgeError("Invalid Age")

        else:
            print("Valid age!")


print("\n===== Q4 Age Verification =====")

try:
    obj = AgeVerification()
    obj.set_age(20)

except ValueError as e:
    print(e)

except UnderAgeError as e:
    print(e)

except InvalidAgeError as e:
    print(e)

finally:
    print("Age Verification Completed")