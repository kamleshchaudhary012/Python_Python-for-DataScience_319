#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jul 29 16:23:21 2026

@author: chaudharykamlesh
"""



roll_no = int(input("Enter your roll_no: "))
name = str(input("Enter your name: "))
age = int(input("Enter your age: "))

subj = ["java","Mathc","eng ","guj","hindi"]
Marks = []

#for m in Marks:
 #   subjes = str(input ("Enter your subj's "))
  #  subj.append(subjes)


for s in subj:
    score = int(input(f"Enter marks for {s}: "))
    Marks.append(score)

total = sum(Marks) 
percent = (total / 500) * 100

print("Total Marks:", total)
print("Percentage: %", percent)

fail = False
for score in Marks:
    if score < 40:
        fail = True
        break 
    
if fail:     
    print("Student has failed, beause student has fail in any Subject's... ") 
else:     
    print("Student has passed...congratulations!")
