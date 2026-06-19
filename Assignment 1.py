# EXERCISE 6 number

# ATTENDENCE CLASS TRACKER
# TOPICS: SETS, LOOPS, CONDITIONS
# 

# --------------CREATING MASTER ROSTER SET OF 10 STUDENT ---------------
all_student = {
  "Chisom", "Gold", "Increase", "Sucess", "Confidence", "Eric",
  "Constance", "Maxwell", "Myra", "Michael"
}

# ---------------CREATING A SEPARATE SETS FOR DAILY ATTENDANCE -------------
Monday_attendance = {"Chisom", "Gold", "Constance", "Confidence", "Eric", "Godwill"}
tuesday_attendance = {"Maxwell", " Constane", "Myra", "Michael", "Succes" "Eric"}
wednesday_attendance = { "Myra", "Michael", "Chisom", "Gold", "Sucess"}

# -------------SET OPERATIONS --------------

# A. Student who attended at least 3 days.
attended_all_three = Monday_attendance & tuesday_attendance & wednesday_attendance 

# B. Students who missed at one day
missed_at_least_one = all_student - attended_all_three

# C. Student who never missed at all.
all_attendees = Monday_attendance | tuesday_attendance | wednesday_attendance
never_attended = all_student - all_attendees

# D. Student who only came once.
only_came_once = set()
for student in all_student:
    attendance_count = 0
    if student in Monday_attendance:
        attendance_count += 1
    if student in tuesday_attendance:
        attendance_count += 1
    if student in wednesday_attendance:
        attendance_count += 1
    if attendance_count == 1:
        only_came_once.add(student)

# ------------ PRINTING RESULTS --------------
print("=" * 50)
print(f"{'CLASS ATTENDANCE REPORT':^50}")
print("=" * 50) 

print(F"\nTotal students in class roast: {len(all_student)}")
print("=" * 50)

print(f"\nAttended all 3 days ({len(attended_all_three)}):")
print(f" -> {attended_all_three if attended_all_three else 'None'}\n")

print(f"Missed at least one day ({len(missed_at_least_one)}):")
print(f" -> {missed_at_least_one if missed_at_least_one else 'None'}\n")

print(f"only came once ({len(only_came_once)}):")
print(f" -> {only_came_once if only_came_once else 'None'}\n")

print(f"Never attended at all ({len(never_attended)}):")
print(f" -> {never_attended if never_attended else 'None'}\n")

print("=" * 50)