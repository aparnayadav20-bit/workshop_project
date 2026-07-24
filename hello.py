print("hello world")

#variables
name="vishnu"
print(name)

city="lucknow"
print(city)

length=20
breath=30
area=length*breath
print(area)

name="aparna"
age=20
college="SRMCEM"
print(name)
print(age)
print(college)

#data types
name="aparna"
age=20
salary=50000.50
istrainer=True
print(type(name))
print(type(age))
print(type(salary))
print(type(istrainer))

#operators
a=20
b=30
print(a+b)
print(a-b)
print(a*b)
print(a/b)

#modulus
print(11%2)

#comparison operators
a=50
b=40
print(a>b)
print(a<b)
print(a==b)

#logical operators
age=21
citizen=True
print(age>=18 and citizen)

#conditions
age=20
if age>=18:
    print("eligible")


age=15
if age>=18:
    print("eligible")
else:
    print("not eligible")


#if elif else
marks=75
if marks>=90:
    print("A")
elif marks>=80:
    print("B")
elif marks>=70:
    print("C")
else:
    print("fail")


#even odd program
number=int(input("enter a number:"))
if number % 2 == 0:
    print("even")
else:
    print("odd")


#positive negative
number=int(input())
if number>0:
    print("positive")
elif number<0:
    print("negative")
else:
    print("zero")


#for loop
for i in range(5):
    print("welcome")
