print("*** STUDENT MANAGEMENT SYSTEM ***")

n = int(input("Enter how many students: "))

students = []

for i in range(n):
    print(f"\nEnter details of Student {i+1}")

    reg_no = int(input("Enter student no: "))
    name = input("Enter name: ")
    dept = input("Enter department: ")
    email = input("Enter email: ")
    mobile = int(input("Enter mobile: "))

    math = int(input("Enter math mark: "))
    science = int(input("Enter science mark: "))
    social = int(input("Enter social mark: "))
    tamil = int(input("Enter tamil mark: "))
    english = int(input("Enter english mark: "))

    total = math + science + social + tamil + english
    avg = total / 5

    if avg >= 90:
        grade = "GRADE A (BIO-MATH)"
    elif avg >= 80:
        grade = "GRADE B (CS-MATH)"
    elif avg >= 70:
        grade = "GRADE C (COM-CS)"
    elif avg >= 60:
        grade = "GRADE D (HISTORY)"
    else:
        grade = "FAIL"

    students.append({
        "reg_no": reg_no,
        "name": name,
        "dept": dept,
        "email": email,
        "mobile": mobile,
        "math": math,
        "science": science,
        "social": social,
        "tamil": tamil,
        "english": english,
        "total": total,
        "avg": avg,
        "grade": grade
    })

print("\n=== STUDENT DETAILS ===")

for s in students:
    print("\n------------------------")
    print("Student No:", s["reg_no"])
    print("Name:", s["name"])
    print("Department:", s["dept"])
    print("Email:", s["email"])
    print("Mobile:", s["mobile"])
    print("Math:", s["math"])
    print("Science:", s["science"])
    print("Social:", s["social"])
    print("Tamil:", s["tamil"])
    print("English:", s["english"])
    print("Total:", s["total"])
    print("Average:", s["avg"])
    print("Grade:", s["grade"])
