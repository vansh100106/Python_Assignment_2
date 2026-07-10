#FIND GRADES

# M = int(input("Enter your number: "))
# if M >= 41 and M <= 50:
#     print("GRADE A")
# elif M >= 31 and M <= 40:
#     print("GRADE B")
# elif M >= 21 and M <= 30:
#     print("GRADE C")
# elif M >= 11 and M <= 20:
#     print("GRADE D")
# else:
#     print("GRADE E")


#GET VALUE

# value = input("ENTER YOUR VALUE: ")
# if value=="P" or value=="p":
#     print("PrepBytes")
# elif value=="Z" or value=="z":
#     print("Zenith")
# elif value=="E" or value=="e":
#     print("Expert Coder")
# elif value=="D" or value=="d":
#     print("Data Structure")


#FIND THE MAXIMUM OUT OF THREE NUMBERS

# A = int(input("ENTER YOUR VALUE OF A: "))
# B = int(input("ENTER YOUR VALUE OF B: "))
# C = int(input("ENTER YOUR VALUE OF C: "))
# if A > B and A > C:
#     print ("A is Greatest")
# elif B > A and B > C:
#     print ("B is Greatest")
# else:
#     print("C is Greatest")


#SECOND SMALLEST

# x = int(input("ENTER VALUE OF x: "))
# y = int(input("ENTER VALUE OF y: "))
# z = int(input("ENTER VALUE OF z: "))

# list = [x,y,z]
# list.sort()
# print(list[1])


#CHECK WHETHER THE TRIANGLE IS ACUTE OR OBTUSE

x = int(input("ENTER VALUE OF x: "))
y = int(input("ENTER VALUE OF y: "))
z = int(input("ENTER VALUE OF z: "))

if x < 90 and y < 90 and z < 90:
    print("The Given Triangle Is An Acute Triangle")
elif x > 90 or y > 90 or z > 90:
    print("The Given Triangle Is An Obtuse Triangle")