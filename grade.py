from functools import reduce

# 1️⃣ Function to calculate average marks
def calculate_average(*args):
    return sum(args) / len(args)


# 2️⃣ Convert marks to grades using lambda + map()
def convert_to_grades(marks):
    # Grading rule: >=90 -> A, 80–89 -> B, 70–79 -> C, <70 -> F
    return list(map(lambda m: "A" if m >= 90 else "B" if m >= 80 else "C" if m >= 70 else "F", marks))


# 3️⃣ Filter function to find passing students (grade != "F")
def get_passing_students(students):
    return list(filter(lambda s: s['grade'] != "F", students))


# 4️⃣ Use reduce() to find highest score
def get_highest_score(students):
    return reduce(lambda x, y: x if x['average'] > y['average'] else y, students)


# 5️⃣ Recursive function to print first n students
def print_students_recursively(students, n=0):
    if n == len(students):
        return
    student = students[n]
    print(f"{n+1}. {student['name']} (Age: {student['age']} | Avg: {student['average']:.2f} | Grade: {student['grade']})")
    print_students_recursively(students, n + 1)


# 6️⃣ Function to create student using **kwargs
def create_student(**kwargs):
    return kwargs


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------

# Create student records dynamically
students = []

students.append(create_student(name="Alice", age=20, marks=[85, 90, 88]))
students.append(create_student(name="Bob", age=21, marks=[60, 70, 68]))
students.append(create_student(name="Charlie", age=19, marks=[95, 92, 97]))
students.append(create_student(name="David", age=22, marks=[50, 55, 65]))

# Process each student's data
for student in students:
    avg = calculate_average(*student["marks"])
    grades = convert_to_grades(student["marks"])
    final_grade = grades[-1]  # Take last subject’s grade or define your own logic
    student["average"] = avg
    student["grade"] = final_grade

# Display all students using recursion
print("\n🎓 All Students:")
print_students_recursively(students)

# Filter passing students
passing_students = get_passing_students(students)
print("\n✅ Passing Students:")
for s in passing_students:
    print(s["name"], "-> Grade:", s["grade"])

# Find highest score using reduce
top_student = get_highest_score(students)
print(f"\n🏆 Top Student: {top_student['name']} (Avg: {top_student['average']:.2f})")
