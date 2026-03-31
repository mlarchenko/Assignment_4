students_math_results = [
{"name": "Олександр", "scores": {"Calculus": 85,
"Algebra": 90, "Discrete Math": 78}},
{"name": "Марія", "scores": {"Calculus": 65, "Algebra":
55, "Discrete Math": 70}},
{"name": "Іван", "scores": {"Calculus": 92, "Algebra": 88,
"Discrete Math": 95}},
{"name": "Анна", "scores": {"Calculus": 45, "Algebra": 60,
"Discrete Math": 50}}
]

def get_successful_students(students_list, passing_score=60):

    students_passed = []
    for i in range(len(students_list)):
        c = 0
        for v in students_list[i]["scores"].values():
            if v >= 60: c += 1
            if c == len(students_list[i]["scores"]):
                students_passed.append(students_list[i])
                c = 0

    return students_passed

print(get_successful_students(students_math_results))

