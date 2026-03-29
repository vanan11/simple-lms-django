from django.db import connection, reset_queries
from lms.models import Course


def naive():
    reset_queries()
    courses = Course.objects.all()
    for c in courses:
        print(c.instructor.username)
    print("Naive:", len(connection.queries))


def optimized():
    reset_queries()
    courses = Course.objects.select_related('instructor')
    for c in courses:
        print(c.instructor.username)
    print("Optimized:", len(connection.queries))