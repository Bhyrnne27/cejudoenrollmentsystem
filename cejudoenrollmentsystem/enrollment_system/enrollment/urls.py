from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
    # Teacher URLs
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('teachers/create/', views.create_teacher, name='create_teacher'),
    path('teachers/update/<int:teacher_id>/', views.update_teacher, name='update_teacher'),
    path('teachers/delete/<int:teacher_id>/', views.delete_teacher, name='delete_teacher'),
    
    # Course URLs
    path('courses/', views.course_list, name='course_list'),
    path('courses/create/', views.create_course, name='create_course'),
    path('courses/update/<int:course_id>/', views.update_course, name='update_course'),
    path('courses/delete/<int:course_id>/', views.delete_course, name='delete_course'),
    
    # Student URLs
    path('students/', views.student_list, name='student_list'),
    path('students/create/', views.create_student, name='create_student'),
    path('students/<int:student_id>/', views.student_detail, name='student_detail'),
    path('students/update/<int:student_id>/', views.update_student, name='update_student'),
    path('students/delete/<int:student_id>/', views.delete_student, name='delete_student'),
    
    # Enrollment URLs
    path('enrollments/', views.enrollment_list, name='enrollment_list'),
    path('enrollments/create/', views.create_enrollment, name='create_enrollment'),
    path('enrollments/update/<int:enrollment_id>/', views.update_enrollment, name='update_enrollment'),
    path('enrollments/delete/<int:enrollment_id>/', views.delete_enrollment, name='delete_enrollment'),
]
