try :
  num = int(input("Enter your integer number : "))
  print(num)
except ValueError as x:
    print("Exception: ", x)
    
print("I am outside th try block")
    