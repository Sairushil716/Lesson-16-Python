result=int(input("Enter a number"))
result1=int(input("Enter another number"))


try:
   
    sum=result/resut1

except ValueError:
    print("Please enter a numerical value")
except ZeroDivisionError:
    print("A number cannot be divisible by 0")
except NameError:
    print(result/result1)
finally:
    print("hi hello and hi")