s = input("Enter sentence: ")
words = s.split()
print(max(words, key=len))
