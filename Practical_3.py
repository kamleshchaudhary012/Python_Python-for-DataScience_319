# practical 3
is_students = []
is_percent = []
is_total = []
is_grade = []
is_student = []

# store in dict
mydict = {}

# high/low total
high = 0
low = 500

for i in range(0, 2):
    roll = str(input("Enter your roll number: "))
    name = input("Enter Student Name: ")
    subj = ["java", "Math", "Eng", "Gujarati", "Python"]
    Marks = []

    stdinfo = [roll, name, subj, Marks]
    stdroll = [roll]
    stdsubj = [subj]
    stdmark = [Marks]
    namelist = [roll]

    for s in subj:
        score = int(input(f"Enter marks for {s}: "))
        Marks.append(score)

    print("Student info :", stdinfo)

    print(f"{name}/{roll} is scoring: , {Marks[0]} in {subj[0]}, {Marks[1]} in {subj[1]}, {Marks[2]} in {subj[2]}, "f"{Marks[3]} in {subj[3]}, {Marks[4]} in {subj[4]}....")

    # convert list to tuple
    ltotuple = tuple(Marks)
    
    # data store in dictionary
    mydict[namelist[0]] = ltotuple
    print("Dictionary is :", mydict)

    total = sum(Marks)
    percent = (total / 500) * 100

    grade = []
    if percent >= 90:
        grade.append("A")

    elif percent >= 0:
        grade.append("B")

    elif percent >= 50:
        grade.append("C")

    elif percent >= 33:
        grade.append("D")

    else:
        grade.append("F")

    print("Total marks is :", total)
    print("Percentage :", percent)
    print("Grade is :", grade)

    avg = sum(ltotuple) / len(ltotuple)

    print("Average is :", avg)

    print(f"{name}/{roll} Highest score : {max(ltotuple)}")
    print(f"{name}/{roll} Lowest score : {min(ltotuple)}")

    # Store data
    is_students.append(stdinfo)
    is_percent.append(percent)
    is_total.append(total)
    is_grade.append(grade[0])

    # Failed student
    if min(Marks) < 33:
        is_student.append(name)
        print(f"{name} fail ....")
    else:
        print(f"{name} pass ....")

    # Highest & Lowest Total
    if total > high:
        high = total
    if total < low:
        low = total

#highest and lower scorer 
print("\High ranker")
for i in range(len(is_students)):
    if is_total[i] == high:
        print("High ranker :",is_students[i][1], ":",is_total[i])


print("\Low ranker")
for i in range(len(is_students)):
    if is_total[i] == low:
        print("Low ranker :",is_students[i][1], ":",is_total[i])


#Class avg
is_clsavg = sum(is_percent) / len(is_percent)
print("\nClass Average")
for i in range(len(is_students)):
    if is_percent[i] > is_clsavg:
        print(is_students[i][1], ":", is_percent[i])


#std and class info 
print("\n==============================")
print("Class Average :", is_clsavg)
print("Highest Total :", high)
print("Lowest Total :", low)
print("Failed Students :", is_student)
print("All Grades :", is_grade)
print("All Student Data :", is_students)

print(f"Dictionary list : student Roll Numbers ..:{list(mydict.keys())}, "
      f"and student marks ..:{list(mydict.values())}")



# store student names in dictionary base on grades
grade_dict = {}
for i in range(len(is_students)):
    grade = is_grade[i]
    name = is_students[i][1]

    if grade not in grade_dict:
        grade_dict[grade] = []
    grade_dict[grade].append(name)

print("\nStudent Dictionary Of Grades :")
print(grade_dict)


#store names in alphabetical order
name_list = []
for i in range(len(is_students)):
    name_list.append(is_students[i][1])
name_list.sort()

print("\nAlphabetic:")
for i in name_list:
    print(i)


#second highest scorer
sec_highest = -1 # here store the highest score
second_highest = -1 # here store the second highest score
highest_name = "" # here store the name of the highest scorer
second_highest_name = "" # here store the name of the second highest scorer

for i in range(len(is_total)):
    if is_total[i] > sec_highest:
        second_highest = sec_highest
        second_highest_name = highest_name
        sec_highest = is_total[i]
        highest_name = is_students[i][1]

    elif is_total[i] > second_highest and is_total[i]!= sec_highest:
        second_highest = is_total[i]
        second_highest_name = is_students[i][1]


print("\nSecond High Scorer :")
if second_highest == -1:
    print("Second highest scorer no have.")
else:
    print(second_highest_name, ":", second_highest)


# store subject average
subj_avg = []
for j in range(len(subj)):
    total_subj = 0
    for i in range(len(is_students)):
        total_subj = total_subj + is_students[i][3][j]
        
    avg_subj = total_subj / len(is_students)
    subj_avg.append(avg_subj)

high_subj_avg = subj_avg[0]
high_subj = subj[0]

for i in range(len(subj_avg)):
    if subj_avg[i] > high_subj_avg:
        high_subj_avg = subj_avg[i]
        high_subj = subj[i]


print("\nSubject with Highest Class Average :")
print(high_subj, ":", high_subj_avg)

# remove duplicate names of students
unique_names = []
duplicate_names = []

for i in range(len(is_students)):
    name = is_students[i][1]
    if name in unique_names:
        if name not in duplicate_names:
            duplicate_names.append(name)
    else:
        unique_names.append(name)


print("\Duplicate student name is..:")
if len(duplicate_names) == 0:
    print("no any student name have duplicate ...")

else:
    for i in duplicate_names:
        print(i)


print("\nUnique student names ..:")
for i in unique_names:
    print(i)