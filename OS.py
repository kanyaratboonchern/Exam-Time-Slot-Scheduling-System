def has_conflict(students1, students2):
    return len(set(students1) & set(students2)) > 0


def schedule_exams(courses):

    sorted_course_names = sorted(courses.keys(), key=lambda x: len(courses[x]), reverse=True)

    slots = []
    schedule = {}

    for course in sorted_course_names:
        placed = False

        for i, slot in enumerate(slots):
            conflict = False

            for scheduled_course in slot:
                if has_conflict(courses[course], courses[scheduled_course]):
                    conflict = True
                    break

            if not conflict:
                slot.append(course)
                schedule[course] = i + 1
                placed = True
                break

        if not placed:
            slots.append([course])
            schedule[course] = len(slots)

    return schedule


courses = {}
try:
    n = int(input("Enter number of courses: "))
    for i in range(n):
        name = input(f"\nCourse name {i+1}: ")
        students = input(f"Students in {name} (space separated): ").split()
        courses[name] = students

    result = schedule_exams(courses)

    print("\n[ สรุปตารางสอบ ]")
    print("-----------------")

    for course in sorted(result.keys()):
        print(f"วิชา: {course:10} → สอบช่วงเวลา (Slot): {result[course]}")

except ValueError:
    print("กรุณาใส่ตัวเลขจำนวนวิชาให้ถูกต้อง")