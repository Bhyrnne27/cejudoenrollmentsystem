from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Teacher, Course, Student, Enrollment


# ============= HOME PAGE =============

def home(request):
    return render(request, 'enrollment/home.html')


# ============= TEACHER CRUD =============

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'enrollment/teacher_list.html', {'teachers': teachers})


def create_teacher(request):
    if request.method == 'POST':
        teacher_name = request.POST.get('teacher_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        
        Teacher.objects.create(
            teacher_name=teacher_name,
            email=email,
            phone_number=phone_number
        )
        return redirect('teacher_list')
    return render(request, 'enrollment/create_teacher.html')


def update_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)
    
    if request.method == 'POST':
        teacher.teacher_name = request.POST.get('teacher_name')
        teacher.email = request.POST.get('email')
        teacher.phone_number = request.POST.get('phone_number')
        teacher.save()
        return redirect('teacher_list')
    
    return render(request, 'enrollment/update_teacher.html', {'teacher': teacher})


def delete_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)
    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')
    return render(request, 'enrollment/delete_teacher.html', {'teacher': teacher})


# ============= COURSE CRUD =============

def course_list(request):
    courses = Course.objects.all().select_related('teacher')
    return render(request, 'enrollment/course_list.html', {'courses': courses})


def create_course(request):
    if request.method == 'POST':
        course_name = request.POST.get('course_name')
        teacher_id = request.POST.get('teacher_id')
        description = request.POST.get('description')
        credits = request.POST.get('credits')
        
        teacher = Teacher.objects.get(teacher_id=teacher_id)
        
        Course.objects.create(
            course_name=course_name,
            teacher=teacher,
            description=description,
            credits=credits
        )
        return redirect('course_list')
    
    teachers = Teacher.objects.all()
    return render(request, 'enrollment/create_course.html', {'teachers': teachers})


def update_course(request, course_id):
    course = get_object_or_404(Course, course_id=course_id)
    
    if request.method == 'POST':
        course.course_name = request.POST.get('course_name')
        teacher_id = request.POST.get('teacher_id')
        course.description = request.POST.get('description')
        course.credits = request.POST.get('credits')
        
        course.teacher = Teacher.objects.get(teacher_id=teacher_id)
        course.save()
        return redirect('course_list')
    
    teachers = Teacher.objects.all()
    return render(request, 'enrollment/update_course.html', {
        'course': course,
        'teachers': teachers
    })


def delete_course(request, course_id):
    course = get_object_or_404(Course, course_id=course_id)
    if request.method == 'POST':
        course.delete()
        return redirect('course_list')
    return render(request, 'enrollment/delete_course.html', {'course': course})


# ============= STUDENT CRUD =============

def student_list(request):
    students = Student.objects.all()
    return render(request, 'enrollment/student_list.html', {'students': students})


def create_student(request):
    if request.method == 'POST':
        student_name = request.POST.get('student_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        date_of_birth = request.POST.get('date_of_birth')
        
        Student.objects.create(
            student_name=student_name,
            email=email,
            phone_number=phone_number,
            date_of_birth=date_of_birth
        )
        return redirect('student_list')
    return render(request, 'enrollment/create_student.html')


def update_student(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    
    if request.method == 'POST':
        student.student_name = request.POST.get('student_name')
        student.email = request.POST.get('email')
        student.phone_number = request.POST.get('phone_number')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.save()
        return redirect('student_list')
    
    return render(request, 'enrollment/update_student.html', {'student': student})


def delete_student(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'enrollment/delete_student.html', {'student': student})


# ============= ENROLLMENT CRUD =============

def enrollment_list(request):
    enrollments = Enrollment.objects.all().select_related('student', 'course')
    return render(request, 'enrollment/enrollment_list.html', {'enrollments': enrollments})


def create_enrollment(request):
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        course_id = request.POST.get('course_id')
        enrollment_date = request.POST.get('enrollment_date')
        grade = request.POST.get('grade')
        
        student = Student.objects.get(student_id=student_id)
        course = Course.objects.get(course_id=course_id)
        
        Enrollment.objects.create(
            student=student,
            course=course,
            enrollment_date=enrollment_date,
            grade=grade if grade else None
        )
        return redirect('enrollment_list')
    
    students = Student.objects.all()
    courses = Course.objects.all()
    return render(request, 'enrollment/create_enrollment.html', {
        'students': students,
        'courses': courses
    })


def update_enrollment(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id)
    
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        course_id = request.POST.get('course_id')
        enrollment.enrollment_date = request.POST.get('enrollment_date')
        enrollment.grade = request.POST.get('grade')
        
        enrollment.student = Student.objects.get(student_id=student_id)
        enrollment.course = Course.objects.get(course_id=course_id)
        enrollment.save()
        return redirect('enrollment_list')
    
    students = Student.objects.all()
    courses = Course.objects.all()
    return render(request, 'enrollment/update_enrollment.html', {
        'enrollment': enrollment,
        'students': students,
        'courses': courses
    })


def delete_enrollment(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id)
    if request.method == 'POST':
        enrollment.delete()
        return redirect('enrollment_list')
    return render(request, 'enrollment/delete_enrollment.html', {'enrollment': enrollment})


# ============= STUDENT DETAILS =============

def student_detail(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    enrollments = Enrollment.objects.filter(student=student).select_related('course', 'course__teacher')
    return render(request, 'enrollment/student_detail.html', {
        'student': student,
        'enrollments': enrollments
    })
