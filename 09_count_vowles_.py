s=input("Enter the string:")
count=0
for ch in s.lower():
    if ch in "a,e,i,o,u":
        count+=1
print("number of vowels:",count)