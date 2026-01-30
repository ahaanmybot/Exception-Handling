try:
    number = int(input("enter a number"))
    print("the number entered is", number)
except ValueError as ex:
    print("exception:",ex) 
print("end")

try:
    num1,num2=eval(input("enter two numbers,separated by a comma"))
    result = num1 / num2
    print("the result is",result)
except ZeroDivisionError:
    print("division by zero is error!!!")
except SyntaxError:
    print("comma is missing.enter a number like 1,2")
except:
    print("wrong input")
else:
    print("no exceptions")
finally:
    print("this will execute no matter what")    