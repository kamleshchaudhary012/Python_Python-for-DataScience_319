import numpy as np

# Batch
raw = "Batch-2026-Computer_Science"
batch = raw.strip()
dept = batch.split("-")[-1].replace("_", " ")

# Subjects and students
subs = ("Mathematics", "Physics", "Chemistry", "Computer Science", "English")

students = [
    "Aarav Sharma", "Vivaan Patel", "Aditya Shah", "Ananya Mehta", "Riya Patel",
    "Priya Desai", "Rahul Joshi", "Sneha Shah", "Arjun Mehta", "Neha Sharma"
]

# Roll numbers
roll = list(range(101, 111))

print("--- Student Roll Number Allocation ---")
for r, name in zip(roll, students):
    print(f"Roll No: {r} | Name: {name}")

# Marks
np.random.seed(42)
marks = np.random.randint(35, 100, size=(10, 5))

# Analysis
total = np.sum(marks, axis=1)
per = (total / 500) * 100
sub_avg = np.mean(marks, axis=0)

high = np.max(marks)
low = np.min(marks)

top = np.argmax(total)
bottom = np.argmin(total)

class_avg = np.mean(per)

high_sub = np.argmax(sub_avg)
low_sub = np.argmin(sub_avg)

sl = marks[:3, -2:]

# Subject search
search = "Computer Science"

if search in subs:
    sub_idx = subs.index(search)
    print(f"\nSubject '{search}' found at index: {sub_idx}")
else:
    sub_idx = -1
    print(f"\nSubject '{search}' not found")

# Distinction
dist = [
    students[i] for i in range(10)
    if per[i] >= 85
]

# Failed students
fail = [
    students[i] for i in range(10)
    if np.any(marks[i] < 40)
]

# Above average
above = [
    students[i] for i in range(10)
    if per[i] > class_avg
]

# Reverse and sort
rev = students[::-1]
alpha = sorted(students)

# Report
print("\n" + "=" * 60)
print(f"       ACADEMIC PERFORMANCE REPORT - {batch.upper()}")
print("=" * 60)

print(f"Batch Name                   : {batch}")
print(f"Department Name              : {dept}")
print(f"Total Number of Students     : {len(students)}")
print(f"Overall Class Avg Percentage : {class_avg:.2f}%")
print(f"Highest Scoring Student      : {students[top]} ({total[top]} Marks)")
print(f"Lowest Scoring Student       : {students[bottom]} ({total[bottom]} Marks)")
print(f"Subject with Highest Average : {subs[high_sub]} ({sub_avg[high_sub]:.2f})")
print(f"Subject with Lowest Average  : {subs[low_sub]} ({sub_avg[low_sub]:.2f})")
print(f"Highest Mark in Class        : {high}")
print(f"Lowest Mark in Class         : {low}")
print(f"Number of Distinction Holders: {len(dist)} {dist}")
print(f"Number of Failed Students    : {len(fail)} {fail}")

print("\n--- Students Above Class Average ---")
print(above)

print("\n--- Reversed Student List ---")
print(rev)

print("\n--- Alphabetical Student List ---")
print(alpha)

print("\n--- Slice: First 3 Students, Last 2 Subjects ---")
print(f"Subjects: {subs[-2:]}")
print(sl)

print("=" * 60)