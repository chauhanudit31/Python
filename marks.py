fail = 0
grace = 7
fm = 0

sub1 = int(input("Enter Marks of Sub 1 : "))
if(sub1 < 40):
    fail = fail + 1
    fm = 40 - sub1

sub2 = int(input("Enter Marks of Sub 2 : "))
if(sub2 < 40):
    fail = fail + 1
    fm = fm + (40 - sub2)

sub3 = int(input("Enter Marks of Sub 3 : "))
if(sub3 < 40):
    fail = fail + 1
    fm = fm + (40 - sub3)

sub4 = int(input("Enter Marks of Sub 4 : "))
if(sub4 < 40):
    fail = fail + 1
    fm = fm + (40 - sub4)

sub5 = int(input("Enter Marks of Sub 5 : "))
if(sub5 < 40):
    fail = fail + 1
    fm = fm + (40 - sub5)

total = sub1 + sub2 + sub3 + sub4 + sub5
print("Total Marks = ", total)
per = total/5 
print("Percentage = ", per)

if fail <= 2:
    if fm <= 7:
        if(per >= 90):
            print("Grade A")
        if(per >= 75 and per <= 89):
            print("Grade B")
        if(per >= 60 and per <= 74):
            print("Grade C")
        if(per >= 40 and per <= 59):
            print("Grade D")
        if(per < 40):
            print("Grade E")
        if(fm > 0):
            print(f"Passing with Grace {fm} Marks..") 
    # else:
    #     print("Fail in More than 2 Subjects..")
else:
    print("Fail")