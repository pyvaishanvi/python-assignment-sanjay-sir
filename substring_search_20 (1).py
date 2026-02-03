s = input("Enter string: ")
sub = input("Enter substring: ")

if sub in s:
    print("True, Index:", s.index(sub))
else:
    print(False)