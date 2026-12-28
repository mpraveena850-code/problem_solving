a=int(input("enter number1:"))
b=int(input("enter number2:"))
c=int(input("enter number3:"))
gcd=min(a,b,c)
for i in range(1,gcd+1):
    if a%i==0 and b%i==0 and c%i==0:
        print(i)



















