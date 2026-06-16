# print("Welcome to Class!")
# num1= int(input("Enter a number: "))
# num2= int(input("Enter another number: "))
# sum = num1 + num2
# print("The sum of the two numbers is: ", sum)
"""
write a Python program:
Ask the user for two numbers
Display sum, Difference and product
"""
num_1 = input("Enter a number: ")
num_2 = input("Enter another number: ")


conv_num_1 = int(num_1)
conv_num_2 = int(num_2)

the_sum = conv_num_1 + conv_num_2
diff = conv_num_1 - conv_num_2
product = conv_num_1 * conv_num_2
avg = the_sum / 2


print("The sum is: ", the_sum)
print(f"The sum of {num_1} and {num_2} is {the_sum}")
print(f"The diff  is: {diff}")
print(f"The product is: {product}")
print(f"The average of {num_1}, {num_2} is: {avg}")