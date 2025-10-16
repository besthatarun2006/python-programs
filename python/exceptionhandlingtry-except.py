try:
    num=int(input("Enter a number:"))
    print(10/num)
except ZeroDivisionError:
    print("Cannot divide by Zero!")
except ValueError:
    print("Invalid input!")
else:
    print("No exception occurred!")
finally:
    print("Execution Complete....")
    
