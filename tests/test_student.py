from student import (
    students,
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student,
)


def setup_function():
    students.clear()


def test_add_student():
    add_student("Manasa", 21, "BCA")
    assert len(view_students()) == 1


def test_search_student():
    add_student("Rahul", 20, "BCA")
    student = search_student("Rahul")
    assert student["name"] == "Rahul"


def test_update_student():
    add_student("Priya", 19, "BSc")
    update_student("Priya", 20, "MCA")

    student = search_student("Priya")

    assert student["age"] == 20
    assert student["course"] == "MCA"


def test_delete_student():
    add_student("Arjun", 22, "BCom")

    result = delete_student("Arjun")

    assert result is True
    assert len(view_students()) == 0


def test_student_not_found():
    assert search_student("Unknown") is None
