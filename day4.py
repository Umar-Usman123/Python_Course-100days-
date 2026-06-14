# WELCOME BACK AFTER A SHORT BREAK OF FEW DAYS
# ---------------



# SLICING OF STRINGS, Functions OF STRINGS , CONCATINATION, F"STRINGS , CHECK-IN STRINGS, , STRING REPETITION

# Slicing

# new= "Yeah! Buddy"

# print(new [:])
# print(new [2:6])
# print(new [5:])
# print(new [6:9])
# print(new [1:9])
# print(new [:2])
# print(new [6:3])
# print(new [-9:-5])
# print(new [3:-6])



# Functions

# an Important thing about strings is that strings are immuteble, when we want to make changes in a string , it is not changed but a new string is sreated having changes we want to do in previous  string.



n = "..!!!@umar@ usman!!!.."
v = "cdvfv dsv fskfh kjhdfjk kaha hoo tum       \n"
print(n.upper())
print(n.lower())
print(n.capitalize())
print(n.replace("umar" , "Mr."))
print(n.split())
print(n.title())
print(n.center(50))
print(n.rstrip(".!"))
print(n.count("m"))
print(len(n))
print(n.endswith("!!"))
print(n.endswith(".."))
print(n.endswith("us", 2,11))
print(n.endswith("us", 2,10))
print(n.find("@"))
print(n.find("Qasim"))
# print(n.index("Qasim"))
print(n.isalnum())
print(n.isprintable())
print(v.isprintable())
print(n.isalpha())

print(n.istitle())
print(v.isspace())
print(v.swapcase())
print(n.swapcase())
print(v.startswith("cdvfv"))
print(v.startswith("kaha"))
print(v.title())


# print(n.count("umar usman"))












print(n.upper())      
print(n.lower())      
print(n.title())      
print(n.capitalize()) 
print(n.replace("umar", "usman"))  
print(n.split(" "))   
print(len(n))         
print(n.strip())      
print(n.count("a"))   
print(n.find("khan")) 


# string Cocatination

a = "jani"
b= "janu"

print(a + " " +b)
print(a,b)  

#String Repetition

print("Ha" * 100)  

#f"strings   (inserts variables directly in strings)

name = "Maharban"
age  =58

print(f"My name is {name} and I am {age} years old.")


# Check-In Strings (boolean)

name = "good boy"

print("Good" in name)      
print("good" in name)    
print("boy" not in name)  
