s = input("Enter string: ")
n = int(input("Enter rotation: "))

n = n % len(s)
print(s[-n:] + s[:-n])
