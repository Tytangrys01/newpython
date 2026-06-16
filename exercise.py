from arithmetic import computer_grade

"""write a program that does grading for scores entered:
1. Ask the user to enter the number of course:
2. Per course ask for course code and the score
3. Display the results of the courses and their course code"""

"""number_of_course = int(input("Enter the number of courses you want to grade: "))
course_list = []
for i in range(number_of_course):
    course_code = input(f"Enter your course code {i+1}: ").capitalize() 
    score = int(input(f"Enter your score {i+1}: "))
    print(" ")

    course = {"code": course_code, "score": score}

    course_list.append(course)

for course in course_list:
    score = course.get("score")
    print(f"{course.get("code")} -{score} - {computer_grade(score)}")"""



"""Write a program that allows the user to perform basic banking option e.g: 
Select an Option:
1 for balance 
2 for recharge
3 for transfer
it ask the user to if they want to perform another transaction after completing one.
there should be a defult balance at the start of the transaction that gets deducted as transaction is perform"""



balance = 30000

another_transaction = True

while another_transaction:
    print("selet an option")
    print("1 for balance")
    print("2 for rechange")
    print("3 for tranfer")
    op_code = input(": ")
    if op_code == "1":
        print(f"Your balance is {balance}")
    elif op_code == "2":
        phone_number = input("Enter the phone number: ")
        amount = int(input("Enter the recharge amount: "))
        if amount > balance:
            print("Insufficent Amount")
        else:
            print("Transfer Sucessful")
            balance = balance - int(amount)
    
    elif op_code == "3":
        account_number = input("Enter account number: ")
        amount = int(input("Enter amount: "))
        if amount > balance:
            print("Insufficent Amount")
        else:
            print("Transfer Sucessful")
            balance = balance - int(amount)
            another = input("Do you want to perform another transaction?\n 1 - Yes \n 2 - No ")
            if another == op_code:
                another_transaction = True
            else:
                another_transaction = False
    else:
        print("Invalid code")