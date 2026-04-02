#--------arthmatic operators-------
a = 7
b = 9
c = a + b
print(c)

#-------assignment Operators-------
a = 4-3 #Assign 4-3 in a
print(a)
b = 6
# b += 3 #increment the value of b by 3 and then assign it to b
b -=3  #decrement ...... ham yaha multiply, division etc ka use bhi  kar sakte bas jaha - hai waha pe *,/ in operater ka use karna hoga.
print(b)

#-------comparison operators-------
# d = 5<4     #yaha pe  5<4 hone pe false aa raha hai qki 4 ,5 se bada nhi hai
#d = 5>4   #true ham yaha <,>,<=,>= ,!= , == etc ka uuse kar sakte
# d = 5!=7  #true
# d = 5!=5  #false
d= 5==5# true
print(d)  

#--------Logical Operator---------

e  = True or False 
print(e)

#Truth table of  or   #dono condition me koi ek true hoga tabhi ttrue return karge nhi to  false
print("True or False  is", True or False)
print("True or True  is", True or True)
print("False or True  is", False or True)
print("False or False  is", False or False)

#Truth table of  and #dono condition me Dono hi true hoga tabhi true return karge nhi to  false.
print("True and False  is", True and False)
print("True and True  is", True and True)
print("False and True  is", False and True)
print("False and False  is", False and False)


# print(not(False)) # yaha true milega
print(not(True)) #false milega ye basically boolean operator pe kaam karta hai,single operand pe operate karta hai  