#WAP to accept marks of 6 students and display them in a sorted manner.

Marks = []
f1 = int(input("Enter Marks here: "))
Marks.append(f1)
f2 = int(input("Enter Marks here: "))
Marks.append(f2)
f3 = int(input("Enter Marks here: "))
Marks.append(f3)
f4 = int(input("Enter Marks here: "))
Marks.append(f4)
f5 = int(input("Enter Marks here: "))
Marks.append(f5)
f6 = int(input("Enter Marks here: "))
Marks.append(f6)
# Marks.sort() sirf f1 = input("Enter Marks here: ") itna likhne pe ye alphabeticaly sort kar dega means pahle 3 ,4 ,5 etc.
Marks.sort()
print(Marks)