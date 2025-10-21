
# Register your models here.
from django.contrib import admin
from .models import Student, Course, Enrollment

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'dob', 'created_at')
    search_fields = ('first_name', 'last_name', 'email')
    # list_filter = ('created_at',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'code', 'credits', 'created_at')
    search_fields = ('name', 'code')
    # list_filter = ('credits',)

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'course', 'enrolled_on')
    list_filter = ('enrolled_on',)
