import random
import string

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))

    return password

if __name__ == "__main__":
    password_length = int(input("Enter the password length: "))

    if password_length < 6:
        print("password should be at least 6 characters")
    else:
        Generated_Password = generate_password(password_length)
        print("Your generated password is: ", Generated_Password)

