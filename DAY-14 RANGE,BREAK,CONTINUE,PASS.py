# 30-1-26 (DAY-14)

#                                                    RANGE()

# RANGE: THE RANGE() FUNCTION RETURNS A SEQUENCE OF NUMBERS, STARTING FROM ZERO(0) BY DEFAULT AND INCREMENTS BY 1 BY 1 AND STOPS BEFORE A SPECIFIED NUMBER.

# START  - STOP  - STEP

# STOP:

'''for i in range(10):
    print(i)'''

# START  -  STOP

'''for i in range(5,15):
    print(i)'''

# TASK-1: 2,4,6,8,10,12,14,16,18


'''for i in range(2,20,2):
    print(i,end=",")'''

    
# TASK-2: 5,10,15,20,25,30,35,40,45

'''for i in range(5,50,5):
    print(i,end=",")'''

    
# TASK-3: 0,3,6,9,12,15,18,21,24,27

'''for i in range(0,30,3):
    print(i,end=",")'''

# TASK-4:

# 91-101   ==> GRADE A
# 81-91    ==> GRADE B
# 71-81    ==> GRADE C
# 51-71    ==> GRADE D
# BELOW 50 ==> FAIL

#my experiment

'''marks=int(input("Enter the Student Marks:"))
for i in range(91,101):
    if i==marks:
        print(i,"GRADE A")
for i in range(81,91):
    if i==marks:
        print(i,"GRADE B")
for i in range(71,81):
    if i==marks:
        print(i,"GRADE C")
for i in range(51,71):
    if i==marks:
        print(i,"GRADE D")
for i in range(50):
    if i==marks:
        print(i,"FAIL")'''

# mam told

'''marks=int(input("Enter Marks:"))
if marks in range(91,101):
    print("Grade-A")
elif marks in range(81,91):
    print("Grade-B")
elif marks in range(71,81):
    print("Grade-C")
elif marks in range(51,71):
    print("Grade-D")
else:
    print("Fail, Study Well....")'''


#                                            BREAK()

# BREAK: THE BREAK() STATEMENT IS USED TO TERMINATE THE ENTIRE LOOP.

'''a=10 #10 9 8
while a>1:
    print(a)
    a-=1
    if a==7:
        break'''

'''a=10 #9 8
while a>1:
    a-=1
    if a==7:
        break
    print(a)'''

for i in range(20):  # 0 to 12
    print(i)
    if i==12:
        break

'''for i in range(20):  # 0 to 11
    if i==12:
        break
    print(i)'''

'''a="python" # using string
for i in a:
    if i=="h":
        break
    print(i)'''



#                                           CONTINUE()

# CONTINUE: THE CONTINUE() STATEMENT IS USED TO SKIP THE CURRENT ITERATION AND REST OF THE CODE WILL CONTINUE.

'''a=20 #10 will be printed because print statement is given before condition
while a>5:
    print(a)
    a-=1
    if a==10:
        continue'''

'''a=20 #10 will not be printed because print statement is given after condition
while a>5:
    a-=1
    if a==10:
        continue
    print(a)'''

'''for i in range(15):
    if i==8:
        continue
    print(i)'''

'''a="python"
for i in a:
    if i=="h":
        continue
    print(i)'''

#                                          PASS()

# PASS: THE PASS() STATEMENT IS A "NULL STATEMENT" IT DOES NOTHING BUT SYNTAXICALLY WE NEED IT.

'''a=20 
while a>5:
    a-=1
    if a==10:
        pass
    print(a)'''

'''for i in range(15):
    if i==8:
        pass
    print(i)'''

'''a="python"
for i in a:
    if i=="h":
        pass
    print(i)'''




        
