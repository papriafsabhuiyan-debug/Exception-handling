try:
  num1 = int(input("Enter a number: "))
  num2 = int(input("Enter a number: "))
  div = num1/num2
  print("Result is : ", div)
  
except ZeroDivisionError:
    print("Division by zero is not allowed")
except ValueError:
    print("Please Enter a numerical value")
except:
    print("Some other error occured")

print("I will execute no matter what happens")
  