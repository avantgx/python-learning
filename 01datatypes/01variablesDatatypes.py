# variables

print("hello kiran")


name = "Bob"
age = 12

print(name + " is " + str(age))

print(
    f"{name}'s age is {age}. Are there any one else \n aged {age} years, here... other than {name}?"
)
print(
    f"if {name} is more than {age} yeras old, \nthen he should have been in a different class."
)
# BELOW   TO BE TRIED HERE..
# Type	Mutable	Example
# int	❌	10
# float	❌	3.14
# str	❌	"hi"
# list	✅	[1,2]
# tuple	❌	(1,2)
# dict	✅	{}
# set	✅	{1,2}
# bool	❌	True
# None	❌	None


# Lists → datasets

# Dicts → JSON / API responses

# Tuples → fixed structures (like DB rows)

# Sets → uniqueness filtering

# None → missing data handling

# IMPORTANT : Variables don’t hold data — they hold references

print("hello")

x = 5
print(x)

name = "python"
print(f"Hello {name}")

print("hey ")
print(f"hello {name}")
