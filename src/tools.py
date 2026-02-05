from langchain.tools import tool
from src.models.student import Student
from src.extentions import db

@tool
def create_student(name: str, email: str, department: str, age: int) -> str:
    """
    Create a new student record in the database.
    Args:
        name (str): Name of the student.
        email (str): Email of the student.
        department (str): Department of the student.
        age (int): Age of the student.
    """
    errors = []
    if not name or not name.strip():
        errors.append("Name is required.")
    if not email or not email.strip():
        errors.append("Email is required.")
    if not department or not department.strip():
        errors.append("Department is required.")
    if not age or age <= 0:
        errors.append("Age must be a positive integer.")
    
    existing_student = Student.query.filter_by(email=email).first()
    if email and existing_student:
        errors.append("A student with this email already exists.")
    
    if errors:
        return f"Errors found: {', '.join(errors)}"

    new_student = Student(name=name, email=email, department=department, age=age)
    db.session.add(new_student)
    db.session.commit()
    return f"Student {name} created successfully with ID {new_student.id}."



list_of_tools = [create_student]