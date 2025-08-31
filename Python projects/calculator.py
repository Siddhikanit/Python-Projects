#ask inputs

num1 = int(input("Enter first Number: "))
num2 = int(input("Enter second Number: "))
operator = input("Enter the operation you want to perform (+,-,*,%, |): ")

#write if statement

if operator == '+' :
    result= ( num1 + num2 )

elif operator == '-':
    result = num1 - num2

elif operator == '*':
    result = num1 * num2

elif operator == '%':
    if num2 != 0:
      result = num1 % num2
    
    else: 
      result = "Cant divide if demoninator is 0"


elif operator == '|':
    result = num1 | num2\
    
else:
    result = "invalid operation"


print(f'The result is: {result}')