num1 = (input("Enter a number: "))
num2 = (input("Enter another number: "))
if num1.isdigit() and num2.isdigit():
    conv_num1 = int(num1)
    conv_num2 = int(num2)
    if conv_num1 > conv_num2:
        print(f"{conv_num1} is greater")
    elif conv_num1 < conv_num2:
        print(f"{conv_num2} is greater")
    else:
        print("The numbers are equal.")            
else:
    print("Please enter valid numbers.")