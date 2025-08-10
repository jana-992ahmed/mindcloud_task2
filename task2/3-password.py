# --- Key Password Generator ---
import string
import random

characters = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation # inserting all the needs
password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
# -------- function start -------
def secure_password (lenght) :
    for _ in range(lenght - 4) :
        password.append(random.choice(characters))
    random.shuffle(password) # deleting this line the password will start with lowercase then uppercase then digit then punctuation
    return "".join(password) # convert the list to string without separator
# -------- function end ----------
lenght = int(input("enter the lenght of the password\n"))
while lenght < 8 :
    print("the lenght should be 8 or greater try again\n")
    lenght = int(input("enter the lenght of the password\n"))

passkey = secure_password(lenght)
print(f"the password is :\n{passkey}")