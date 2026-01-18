try:
    num1,num2 = eval(input("Enter two numbers separated by a comma: "))
    result = num1 / num2
    print("the result is:", result)

except ZeroDivisionError :
    print("Exception: Division by zero is not allowed.")

except SyntaxError:
    print("Comma is missing. enter numbers seperated by a comma like this 23,45")

except:
    print("wrong input")        

else:
    print("No exceptions occurred.")

finally:
    print("this will execute no matter what")