from django.db import models


class Teacher(models.Model):
    teacher_id = models.AutoField(primary_key=True)
    teacher_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    
    def __str__(self):
        return self.teacher_name
    
    class Meta:
        db_table = 'teacher'


class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_name = models.CharField(max_length=200)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    credits = models.IntegerField(default=3)
    
    def __str__(self):
        return self.course_name
    
    def get_enrolled_count(self):
        """Return number of students enrolled"""
        return self.enrollment_set.count()
    
    class Meta:
        db_table = 'course'


class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    student_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    date_of_birth = models.DateField()
    
    def __str__(self):
        return self.student_name
    
    def get_enrolled_courses(self):
        """Return all courses this student is enrolled in"""
        return Course.objects.filter(enrollment__student=self)
    
    def get_total_credits(self):
        """Calculate total credits enrolled"""
        total = 0
        for enrollment in self.enrollment_set.all():
            total += enrollment.course.credits
        return total
    
    class Meta:
        db_table = 'student'


class Enrollment(models.Model):
    """Junction table for many-to-many relationship between Student and Course"""
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateField()
    grade = models.CharField(max_length=2, blank=True, null=True)
    
    def __str__(self):
        return f"{self.student.student_name} - {self.course.course_name}"
    
    class Meta:
        db_table = 'enrollment'
        unique_together = ('student', 'course')
