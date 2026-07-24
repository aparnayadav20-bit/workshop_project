#fuctions
def greet():
    print("welcome tp python")
    greet()

def add(a,b):
    print("sum=",a+b)
add(10,20)

def square(num):
    return num*num
result=square(5)
print(result)


#built-in function
print("hello")
len("python")

#list
fruits=["apple","mango","grapes"]
print(fruits)

numbers=[10,20,30]
print(numbers[1])


#list operations
fruits=["apple","mango"]
fruits.append("banana")
print(fruits)


#remove item
fruits.append("apple")
print(fruits)


#loop through list
fruits=["apple","banana","mango"]
for fruit in fruits:
    print(fruits)


#tuples
colors=("red","green","blue")
print(colors)


#sets
numbers={10,20,30,40}
print(numbers)


#dictionaries
student={
    "name":"rahul",
     "age":20
}


