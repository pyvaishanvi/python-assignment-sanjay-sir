num=int(input("enter the no. :"))
sum_odd=0
for i in range(1,num+1):
    if(i%2!=0):
        sum_odd+=i
        print("odd no",i)
print("sum of odd number",sum_odd)
    