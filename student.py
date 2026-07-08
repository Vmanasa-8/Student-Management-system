students = []


def add_student(name, age, course):
    student = {
        "name": name,
        "age": age,
        "course": course
    }
    students.append(student)
    return student


def view_students():
    return students


def search_student(name):
    for student in students:
        if student["name"].lower() == name.lower():
            return student
    return None


def update_student(name, age, course):
    student = search_student(name)

    if student:
        student["age"] = age
        student["course"] = course
        return student

    return None


def delete_student(name):
    student = search_student(name)

    if student:
        students.remove(student)
        return True

    return False
