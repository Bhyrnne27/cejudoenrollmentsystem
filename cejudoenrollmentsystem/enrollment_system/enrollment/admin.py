from django.contrib import admin
from .models import Teacher, Course, Student, Enrollment


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['teacher_id', 'teacher_name', 'email', 'phone_number']
    search_fields = ['teacher_name', 'email']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['course_id', 'course_name', 'teacher', 'credits', 'get_enrolled_count']
    search_fields = ['course_name']
    list_filter = ['teacher', 'credits']
    
    def get_enrolled_count(self, obj):
        return obj.get_enrolled_count()
    get_enrolled_count.short_description = 'Enrolled Students'


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'student_name', 'email', 'phone_number', 'date_of_birth']
    search_fields = ['student_name', 'email']


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'enrollment_date', 'grade']
    list_filter = ['course', 'enrollment_date', 'grade']
    search_fields = ['student__student_name', 'course__course_name']
