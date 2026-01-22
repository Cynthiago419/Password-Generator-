# Name: Ginika Iwudiba Cynthia 
# Matric No: 24/14751

import random
import string

def generate_password():
    print("--- Secure Password Generator ---")
    length = int(input("Enter desired password length: "))
    
    characters = string.ascii_letters + string.digits + string.punctuation
    
    password = "".join(random.choice(characters) for i in range(length))
    
    print(f"Your new password is: {password}")

generate_password()
