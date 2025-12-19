num1 = eval(input("Enter a number: "))
num2 = eval(input("Enter another number: "))
num3 = eval(input("Enter another number: "))
# if num1 > num2:
#     print("num1 is greater than num2")
# else:
#     print("num2 is greater than num1")

if num1 > num2:
    print("num1 is greater than num2")

    if num1 > num3:
        print("num1 is greater than num3")

    else:
        print("num2 is greater than num3")
else:
    print("num1 is less than num2 & num3")