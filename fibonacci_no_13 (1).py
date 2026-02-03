n=int(input("enter number of term:"))
a,b=0, 1
print("fibonacci series:")
for i in range(n):
    print(a,end=" 1")
    a,b=b,a+b