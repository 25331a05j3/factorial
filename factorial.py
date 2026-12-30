# factorial
n=int(input("enter a number:"))
result=1
if n<1:
    print("negative number")
else:
    for i in range(1,n+1):
        result=result*i
    print("factorial:",result)
