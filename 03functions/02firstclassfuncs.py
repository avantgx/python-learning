
#in python functions are objects

def greet():
    print("Hello World")

f=greet
f()

# Function returning functions  - is the base for closure

def outer():
    print("the outer")
    def inner():
        print("in inner")
    return inner

f=outer()#f = inner now
print(f())# calling inner now

# another way to write this

def outer():
    print("the outer")
    def inner():
        print("in inner")
        return("INNER")
    return inner

f=outer()#f = inner now as outer returns inner()
j=f()# calling inner now
print(f"printing j {j}")
print(f"printing f {f}")

# LAMBDA FUNCTIONS , nameless . anonymous
add=lambda a,b: a+b

print(add(3,4))

