#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jul 29 17:24:29 2026
@author: chaudharykamlesh
"""


name = str(input("Enter your name: "))
subj = ["java","Mathc","eng" ]
Marks = []


for s in subj:
    score = int(input(f"Enter marks for {s}: "))
    Marks.append(score)


ltotuple =tuple(Marks) #convet into tuple 
print("List To tuple store the student marks",ltotuple)

mydict = {}
mydict[name] = ltotuple

print("Dictionary cis ...", mydict)



avg = sum(ltotuple) / len(ltotuple)
print("avrage is:",avg)

print(max(ltotuple))
print(min(ltotuple))


unique_marks = set(ltotuple)
print("uniq set ..", unique_marks)


