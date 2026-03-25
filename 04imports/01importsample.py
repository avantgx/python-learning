
import math
print(math.sqrt(16))#this line works because the math lib is imported at top

print(math.pi)


#custom lib import attempt
import calculatorx as cx # alias is optional
print(cx.calc_sum(2,4,6))
x=cx.calc_multby26(2)
print(x)

from calculatorx import calc_multby26  #only specific function imported
#from calculatorx import calc_multby26 as cmb. # is also possible
print(calc_multby26(3))

#from math import sqrt #another way of importing: imports specific functions only.