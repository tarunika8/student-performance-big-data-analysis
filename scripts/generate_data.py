import csv
import random

names = ["Arun", "Priya", "Karthik", "Divya", "Rahul",
         "Sneha", "Vijay", "Ananya", "Rohit", "Meera"]

departments = ["CSE", "IT", "ECE", "EEE", "MECH"]

fields = [
    "student_id", "name", "department", "age", "gender",
    "attendance", "internal_marks", "assignment_marks",
    "final_marks", "total_marks", "grade", "result"
]

with open("dataset/students.csv", "w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for i in range(1, 10001):

        internal = random.randint(0, 30)
        assignment = random.randint(0, 20)
        final = random.randint(0, 50)

        total = internal + assignment + final

        if total >= 90:
            grade = "A"
        elif total >= 80:
            grade = "B"
        elif total >= 70:
            grade = "C"
        elif total >= 60:
            grade = "D"
        else:
            grade = "F"

        result = "Pass" if total >= 50 else "Fail"

        student = {
            "student_id": i,
            "name": random.choice(names),
            "department": random.choice(departments),
            "age": random.randint(18, 23),
            "gender": random.choice(["Male", "Female"]),
            "attendance": random.randint(40, 100),
            "internal_marks": internal,
            "assignment_marks": assignment,
            "final_marks": final,
            "total_marks": total,
            "grade": grade,
            "result": result
        }

        writer.writerow(student)

print("Successfully generated 10,000 student records!")
