password=input("Enter the password (Minimum length is 8) : ")

if len(password)>=8:
    print("Valid password")
if len(password)<8:
    print("Invalid password \npassword must be 8 character long")