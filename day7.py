# MATCH CASE - FOR LOOP - RANGE FUNCTION


#Match Case

role= input("what is your role here : ")

match role:
    case role if role == "admin":
        print("Welcome Admin! You have full access.")
    case role if role == "teacher":
        print("Welcome Teacher! You can manage students.")
    case role if role == "student":
        print("Welcome Student! You can view courses.")
    case role if role == "guest":
        print("Welcome Guest! You have limited access.")
    case _:
        print(f"{role}  is Unknown role! Access denied.")    


day = input("Enter day number (1-7): ")

match day:
    case "1":
        print("Monday")
    case "2":
        print("Tuesday")
    case "3":
        print("Wednesday")
    case "4":
        print("Thursday")
    case "5":
        print("Friday")
    case "6":
        print("Saturday")
    case "7":
        print("Sunday")
    case _:
        print("Invalid day number!")


num1     = float(input("Enter first number: "))
num2     = float(input("Enter second number: "))
operator = input("Enter operator (+,-,*,/): ")

match operator:
    case "+":
        print(f"Result: {num1 + num2}")
    case "-":
        print(f"Result: {num1 - num2}")
    case "*":
        print(f"Result: {num1 * num2}")
    case "/":
        if num2 == 0:
            print("Cannot divide by zero!")
        else:
            print(f"Result: {num1 / num2}")
    case _:
        print("Invalid operator!")


day = input("Enter day: ")

match day:
    case "Saturday" | "Sunday":
        print("It's Weekend! ")
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("It's a Weekday ")
    case _:
        print("Invalid day!")


marks = int(input("Enter marks: "))

match marks:
    case marks if marks >= 90:
        print("Grade A+ ")
    case marks if marks >= 80:
        print("Grade A")
    case marks if marks >= 70:
        print("Grade B")
    case marks if marks >= 50:
        print("Grade C")
    case _:
        print("Failed ")


# For Loop and Range

name = 'Omar Osman Hassan'
for letters in name:
    print(letters)
 

print("----------")

fruits = ["apple", "mango", "banana"]

for fruit in fruits:
    print(fruit)

print("----------")

fruits = ["apple", "mango", "banana"]

for fruit in fruits:
    print(fruit)
    for x in fruit:
        print(x)

print("----------")

for i in range(5):
    print(i)
for i in range(1, 6) :
    print(i)
for i in range(1, 10, 2):
    print(i)
for i in range(10, 0, -1):
    print(i)
for i in range(-7):
    print(i)

print("----------")

for i in range(3):
    print(i)
else:
    print("Loop finished!")


print("----------")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

print("----------")



for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}")
    print("----------")


 
