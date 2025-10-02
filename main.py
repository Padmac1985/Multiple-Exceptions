#Write a program to check how the exceptions and finally statement works






try:

    x = float(input("Enter a number: "))

    y= float(input("Enter another number: "))
    if(x % y == 0):
        print("The numbers are divisible! ")

    else:
        print("The numbers are not divisible! ")

except ZeroDivisionError:
    print(" You can't divide a number by zero. ")

except ValueError:
     print(" The values error. ")

finally:
    print(" Put other numbers. ")