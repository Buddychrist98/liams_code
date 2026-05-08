
print("_"*100)
variable_trial = int(input("enter a number between 1 and 10: "))
while (variable_trial < 1 or variable_trial > 10):
    print("the number is out of range")
    variable_trial = int(input("enter a number between 1 and 10: "))
    
variable_square = variable_trial ** 2
print(f"the square of {variable_trial} is {variable_square}")
print("_"*100)
print("porcamadonna")