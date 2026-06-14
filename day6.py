# EXERCISE GIVEN BY HARIS ALI KHAN 
# TIME OF THE DAY


import time
timex=time.strftime('%H hour :%M minute: %S second') 
time1=time.strftime('%H hour') 
time2=time.strftime('%M minute') 
time3=time.strftime('%S second') 
print(timex)
print(time1)
print(time2)
print(time3)

name = input("enter you name:")
timen = time.strftime('%H :%M: %S ') 
timep = int(time.strftime ('%H'))
a= name.capitalize()
if(4<timep>12):
    print(f"hi {a}! Good Morning. It is {timen}")
elif(12<timep>19):
    print(f"hi {a}! Good Evening. It is {timen}")
else:
    print(f"hi {a}! Good night. It is {timen}")