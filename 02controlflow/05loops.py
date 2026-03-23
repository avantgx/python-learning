#this is to demo some features related to loops and control structures
# break
# continue
# pass - used in base class, exception handling, later implementation intend
 
#using continue
for i in range(10):
    if i in(3,5):
        continue
    print(i)

#using break
numbers=[2,4,5,6,7,8,9]
value_to_find=7
found=False
for i in numbers:
    if i ==value_to_find:
        found=True
        break

if found==True:
    print(f"{value_to_find} is present")
else:
    print(f"{value_to_find} not present")

#using else with loops for cleaner code
numbers=[2,4,5,6,7,8,9]
value_to_find=756

for i in numbers:
    if i ==value_to_find:
        found=True
        print(f"{value_to_find}  FOUND")
        break
else:
    print(f"{value_to_find} NOT FOUND")
#using pass
if found==True:
    pass    #because this could not be left empty , could have resulted in compile err
# Action	Shortcut
# indent right	Tab
# indent left	Shift + Tab