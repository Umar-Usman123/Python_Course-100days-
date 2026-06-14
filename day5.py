# iF, iF-ELSE, ELIF, NESTED IF



a= int(input("enter your age :"))
print("You are ", a , "year old")
# print(a>18)
# print(a<18)
# print(a==18)
# print(a!=18)

# print(a<=18)
# print(a>=18)
#if
if (a>18):
    print("yOU are adult")
#if-elsse
if (a>18):
    print("YOu can marry someone")
else:
    print("Itni b kia jaldi ha")

 #elif

marks=int(input("enter your marks :"))

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")


#Nested if


#( program for password)

username = input("Enter username: ")
password = input("Enter password: ")

if username == "Jani":
    if password == "78963":
        print("Login successful! Welcome Jani 👋")
    else:
        print("Wrong password!")
else:
    print("Username not found!")


#( program for job intrerview)

age = int(input("Enter your age: "))
degree = input("Do you have a degree? (yes/no): ")
experience = int(input("Years of experience: "))

if age >= 22:
    if degree == "yes":
        if experience >= 2:
            print("Congratulations! You are selected ")
        else:
            print("Sorry, need at least 2 years experience")
    else:
        print("Sorry, degree is required")
else:
    print("Sorry, minimum age is 22")


#( program for ATM Machine)

balance = 10000
pin = 1234

entered_pin = int(input("Enter your PIN: "))

if entered_pin == pin:
    amount = int(input("Enter amount to withdraw: "))
    if amount > 0:
        if amount <= balance:
            if amount % 500 == 0:
                balance = balance - amount
                print(f"Please collect Rs.{amount}")
                print(f"Remaining balance: Rs.{balance}")
            else:
                print("Amount must be in multiples of 500")
        else:
            print("Insufficient balance!")
    else:
        print("Amount must be greater than 0")
else:
    print("Wrong PIN! Transaction cancelled.")

#( program for Student Rresult Sydtem)


name    = input("Enter student name: ")
marks   = int(input("Enter marks out of 100: "))

if marks >= 0 and marks <= 100:
    if marks >= 90:
        grade = "A+"
        status = "Passed"
    elif marks >= 80:
        grade = "A"
        status = "Passed"
    elif marks >= 70:
        grade = "B"
        status = "Passed"
    elif marks >= 60:
        grade = "C"
        status = "Passed"
    elif marks >= 50:
        grade = "D"
        status = "Passed"
    else:
        grade = "F"
        status = "Failed"

    if status == "Passed":
        print(f"\n{name} has PASSED with grade {grade} 🎉")
    else:
        print(f"\n{name} has FAILED ❌ Please work harder!")
else:
    print("Invalid marks! Enter between 0 and 100")


#( program for tickt-price System)

age        = int(input("Enter age: "))
is_student = input("Are you a student? (yes/no): ")
is_member  = input("Are you a member? (yes/no): ")

if age < 5:
    print("Free entry! 🎉")
elif age <= 12:
    if is_student == "yes":
        print("Ticket price: Rs.100 (child student discount)")
    else:
        print("Ticket price: Rs.150 (child)")
elif age <= 60:
    if is_member == "yes":
        print("Ticket price: Rs.200 (member discount)")
    elif is_student == "yes":
        print("Ticket price: Rs.250 (student discount)")
    else:
        print("Ticket price: Rs.400 (full price)")
else:
    print("Ticket price: Rs.150 (senior citizen discount)")