# Django specific settings
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

from crud.models import *
from datetime import date

# ========================
# CLEAN DATA
# ========================
def clean_data():
    """Delete all data to start fresh."""
    Enrollment.objects.all().delete()
    Lesson.objects.all().delete()
    Course.objects.all().delete()
    Instructor.objects.all().delete()
    Learner.objects.all().delete()
    User.objects.all().delete()
    print("All existing data deleted.")

# ========================
# INSTRUCTORS
# ========================
def write_instructors():
    """Add instructor records."""
    instructors = [
        Instructor(first_name='John', last_name='Doe', dob=date(1962, 7, 16),
                   full_time=True, total_learners=30050),
        Instructor(first_name='Yan', last_name='Luo', dob=date(1962, 7, 16),
                   full_time=True, total_learners=30050),
        Instructor(first_name='Joy', last_name='Li', dob=date(1992, 1, 2),
                   full_time=False, total_learners=10040),
        Instructor(first_name='Peter', last_name='Chen', dob=date(1982, 5, 2),
                   full_time=True, total_learners=2002)
    ]
    for inst in instructors:
        inst.save()
    print("Instructor objects all saved.")
    return instructors

# ========================
# COURSES
# ========================
def write_courses(instructors):
    """Add course records and link instructors."""
    course_cloud_app = Course(
        name="Cloud Application Development with Database",
        description="Develop and deploy applications on the cloud"
    )
    course_cloud_app.save()
    course_cloud_app.instructors.add(instructors[0], instructors[1])  # John & Yan

    course_python = Course(
        name="Introduction to Python",
        description="Learn core Python concepts and hands-on experience via a capstone project"
    )
    course_python.save()
    course_python.instructors.add(instructors[2], instructors[3])  # Joy & Peter

    print("Course objects all saved.")
    return [course_cloud_app, course_python]

# ========================
# LESSONS
# ========================
def write_lessons(courses):
    """Add lessons linked to courses."""
    lessons = [
        Lesson(title='Lesson 1', content="Object-relational mapping project", course=courses[0]),
        Lesson(title='Lesson 2', content="Deploying Django apps to the cloud", course=courses[0]),
        Lesson(title='Lesson 3', content="Python basics and syntax", course=courses[1]),
        Lesson(title='Lesson 4', content="Building a Python capstone project", course=courses[1])
    ]
    for lesson in lessons:
        lesson.save()
    print("Lesson objects all saved.")

# ========================
# LEARNERS
# ========================
def write_learners():
    """Add learner records."""
    learners = [
        Learner(first_name='James', last_name='Smith', dob=date(1982, 7, 16),
                occupation='data_scientist', social_link='https://www.linkedin.com/james/'),
        Learner(first_name='Mary', last_name='Smith', dob=date(1991, 6, 12),
                occupation='dba', social_link='https://www.facebook.com/mary/'),
        Learner(first_name='Robert', last_name='Lee', dob=date(1999, 1, 2),
                occupation='student', social_link='https://www.facebook.com/robert/'),
        Learner(first_name='David', last_name='Smith', dob=date(1983, 7, 16),
                occupation='developer', social_link='https://www.linkedin.com/david/'),
        Learner(first_name='John', last_name='Smith', dob=date(1986, 3, 16),
                occupation='developer', social_link='https://www.linkedin.com/john/'),
        # Extra learners
        Learner(first_name='Emily', last_name='Davis', dob=date(1990, 11, 25),
                occupation='data_scientist', social_link='https://www.linkedin.com/emilydavis/'),
        Learner(first_name='Sophia', last_name='Brown', dob=date(1988, 4, 10),
                occupation='student', social_link='https://www.twitter.com/sophiabrown/'),
        Learner(first_name='Michael', last_name='Wilson', dob=date(1995, 8, 30),
                occupation='dba', social_link='https://www.facebook.com/michaelwilson/')
    ]
    for learner in learners:
        learner.save()
    print("Learner objects all saved.")
    return learners

# ========================
# ENROLLMENTS
# ========================
def write_enrollments(learners, courses):
    """Link learners to courses via enrollment."""
    Enrollment.objects.create(learner=learners[0], course=courses[0], mode='audit')
    Enrollment.objects.create(learner=learners[1], course=courses[0], mode='honor')
    Enrollment.objects.create(learner=learners[2], course=courses[1], mode='audit')
    Enrollment.objects.create(learner=learners[3], course=courses[1], mode='honor')
    Enrollment.objects.create(learner=learners[4], course=courses[0], mode='audit')
    Enrollment.objects.create(learner=learners[5], course=courses[1], mode='honor')
    print("Enrollment objects all saved.")

# ========================
# MAIN
# ========================
if __name__ == "__main__":
    clean_data()
    instructors = write_instructors()
    courses = write_courses(instructors)
    write_lessons(courses)
    learners = write_learners()
    write_enrollments(learners, courses)
