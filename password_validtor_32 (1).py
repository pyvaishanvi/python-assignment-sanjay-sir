s = input("Enter password: ")

if (len(s) >= 8 and
    any(c.isupper() for c in s) and
    any(c.islower() for c in s) and
    any(c.isdigit() for c in s) and
    any(not c.isalnum() for c in s)):
    print("Valid")
else:
    print("Invalid")