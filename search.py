#for loop
for i in range(5):
    print(i)


#range
for i in range(1,11):
    print(i)


#multiplication
num=6
for i in range(1,11):
    print(num*i)


#sum of numbers
sum=0
for i in range(1,100):
    sum=sum+i
    print(sum)


#while loop
count=1
while count<=6:
    print(count)
    count+=1


#star pattern
for i in range(1,6):
    print("*"*i)


#calculator program
num1=float(input("enter a first number:"))
num2=float(input("enter a second number:"))
choice =input("enter(+,-,*,/):")
if choice=="+":
   print("result=",num1+num2)
elif choice=="-":
    print("result=",num1-num2)
elif choice=="*":
    print("result=",num1*num2)
elif choice=="/":
    if num2!=0:
     print("result=",num1/num2)
    else:
     print("cannot divide by zero")
else:
     print("invalid choice")


#grade caluclator program
marks=int(input("enter marks:"))
if marks>=90:
    print("grade:A+")
elif marks>=85:
    print("grade:A")
elif marks>=75:
    print("grade:B")
elif marks>=65:
    print("grade:C")
else:
    print("grade:fail")


#functions
def greet():
    print("welcome to python")
greet()
