n=int(input("Enter the no:"))
num=n+1
while True:
    for i in range(2,num):
        if num%i==0:
            break
    else:
        print("fist prime no.:",num)
        break
    num+=1
