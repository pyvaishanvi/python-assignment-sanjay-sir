n = int(input("Enter a single digit(0-9): "))

words = ["Zero", "One", "Two", "Three", "Four",
         "Five", "Six", "Seven", "Eight", "Nine"]

if 0 <= n <= 9:
    print(words[n])
else:
    print("Invalid input")