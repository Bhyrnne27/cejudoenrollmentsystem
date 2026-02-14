# Student Enrollment System - Django

Complete student-course enrollment system with many-to-many relationships.

**Student:** Cejudo  
**Course:** IT3R7  

## Features

- ✅ Student Management
- ✅ Teacher Management  
- ✅ Course Management
- ✅ Enrollment System (Students can enroll in many courses)
- ✅ Full CRUD Operations
- ✅ Green/Orange Theme

## Quick Start

1. Extract the folder
2. Open terminal in the folder
3. Run:
```bash
python -m pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
4. Visit: http://127.0.0.1:8000/

## Database Models

- **Teacher** (teacher_id, teacher_name, email, phone_number)
- **Course** (course_id, course_name, teacher FK, description, credits)
- **Student** (student_id, student_name, email, phone_number, date_of_birth)
- **Enrollment** (student FK, course FK, enrollment_date, grade)

Each course is taught by one teacher. A student can take many courses.
