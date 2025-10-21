from django.core.management.base import BaseCommand
from core.models import Student, Course, Enrollment

class Command(BaseCommand):
    help = "Seeds the database with initial Student, Course, and Enrollment data"

    def handle(self, *args, **kwargs):
        # Clear old data (optional)
        Enrollment.objects.all().delete()
        Student.objects.all().delete()
        Course.objects.all().delete()

        # Create students
        s1 = Student.objects.create(first_name="John", last_name="Doe", email="john@example.com", dob="2000-05-12")
        s2 = Student.objects.create(first_name="Alice", last_name="Smith", email="alice@example.com", dob="1999-09-08")

        # Create courses
        c1 = Course.objects.create(name="Python Programming", code="CS101", description="Intro to Python", credits=3)
        c2 = Course.objects.create(name="Data Structures", code="CS102", description="Learn data structures", credits=4)

        # Enroll students
        Enrollment.objects.create(student=s1, course=c1)
        Enrollment.objects.create(student=s2, course=c1)
        Enrollment.objects.create(student=s2, course=c2)

        self.stdout.write(self.style.SUCCESS('✅ Database seeded successfully!'))
