#     #    Part A
import math
A=math.sqrt(144)
print(A)
B=math.pow(7,4)
print(B)
C=math.pi 
print(C)
r=10
A=math.pi*r**2
print(A)
#     #    OR
A=math.pi*math.pow(r,2)
print(A)
#         # Part B
import random
Randomno=random.randint(50,100)
print(Randomno)
OTP=random.randint(100000,999999)
print(OTP)
Fruits=["Guava","Melon","apple","Mango","Dates"]
D=random.choice(Fruits)
# print(D)
#       #Part C
import datetime
from datetime import datetime
print(datetime.now())
from datetime import date
print(date.today())

import time
print("program satrted")
time.sleep(3)
print("program finished")
     # Part D
import csv
fileA=open("file.csv","r")
dataA=csv.reader(fileA)
for row in dataA:
     if row[0]=="2019":
         print(row)
     if row[1]=="D":
         print(row)
     if row [2]=="construction":
         print(row)
    
fileA.close()

fileB=open("file1.csv","r")
dataB=csv.reader(fileB)
for row in dataB:
     if row[1]=="E":
        print(row)
     if row[2]=="wholesale trade":
         print(row)
     if row[6]=="count":
         print(row)
fileB.close()
fileC=open("file1,csv","r")
dataC=csv.reader(fileC)
for row in dataC:
    if row[1]=="total":
        print(row)
    if row[2]=="0":
        print(row)
    if row[5]=="978":
        print(row)
fileC.close()

 
    



