import random as ra
import string

# All symbols, letters and numbers
numbers = list("0123456789")
letters = list(string.ascii_letters)
symbols = list(string.punctuation)

pool = numbers + letters + symbols # result 


def size_password():
    try:
        size = int(input("Put the size password: "))
        return size
    except Exception as error:
        print(f"Error: {error}")


def generate_password():
    size_pw = size_password()
    result_pw = ""

    for _ in range(size_pw):
        result_pw += ra.choice(pool)

    return result_pw
 


my_safe_pw = generate_password()
print(my_safe_pw)



