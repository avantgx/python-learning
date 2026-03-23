#basic function

def greet():
    print("Hello Python")

greet()

#with param

def greet(name):
    print ("Hello ",name)

greet("WORLD")

#func returns value

def add(a,b):
    return a+b
result=add(4,3)
print(result)
print(add(3,5))#short form


#default params
def greet(name="World"):    
    print(f"Hello, {name}. Welcome to python functions")


greet()
greet("Universe")

#named params

def greet(firstname, lastname):
    print(f"Hello {firstname} {lastname}")

greet("issac", "Newton")
greet(lastname="newton", firstname="issac")#order doesnt matter

#it is not mandatory to add types in python. however large production code

#define types, for readaility and static analysis tools. it is not enforced at compile time/run time

#types defined for readability - good practice

def greet(name:str)->str:
    return f"Hello {name}"

print(greet("PYTHON"))


#variable args
def total(*numbers):
    return sum(numbers)

print(total(1,2,3,4))

#**kwargs allows a function to accept any number of named (keyword) arguments 
# and collects them into a dictionary.

def print_user(**user_details):
    print("user details received:")
    for key,value in user_details.items():
        print(f"{key,value}") #{} in f-strings evaluate any valid Python expression, not just variables.also Tuple is created by comma, not parentheses

print_user(
    name="Bob Smith",
    role="Senior Backend Engineer",
    company="Meta",
    experience=12,
    location="San Francisco",
    skills=["Python", "Distributed Systems", "AI"]
    
)