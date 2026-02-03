s = input("Enter string: ").lower()
alphabet = set("abcdefghijklmnopqrstuvwxyz")
present = set(s)

missing = alphabet - present
print("Missing characters:", missing)
