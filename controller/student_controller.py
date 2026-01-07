from model.student_model import (
    get_all_students,
    get_student_by_id,
    add_student,
    delete_student
)

from model.student_model import update_student

def modify_student(student_id, data):
    update_student(student_id, data["name"], data["email"])
    
def fetch_students():
    return get_all_students()

def fetch_student(student_id):
    return get_student_by_id(student_id)

def create_student(data):
    add_student(data["name"], data["email"])

def remove_student(student_id):
    delete_student(student_id)

