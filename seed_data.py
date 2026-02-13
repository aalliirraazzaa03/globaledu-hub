from users.models import User
from courses.models import Category, Course, Module, Lesson
from enrollment.models import Enrollment

def run():
    # Categories
    cat_cs, _ = Category.objects.get_or_create(name="Computer Science", slug="cs")
    cat_bus, _ = Category.objects.get_or_create(name="Business", slug="business")
    cat_art, _ = Category.objects.get_or_create(name="Arts", slug="arts")

    # Admin/Instructor
    admin = User.objects.get(username='admin')

    # Courses
    c1, _ = Course.objects.get_or_create(
        title="Advanced Python for Enterprise",
        slug="adv-python",
        instructor=admin,
        category=cat_cs,
        description="Master Python for large scale systems.",
        price=99.99,
        is_published=True
    )
    
    c2, _ = Course.objects.get_or_create(
        title="Business Strategy 101",
        slug="biz-strat",
        instructor=admin,
        category=cat_bus,
        description="Learn the fundamentals of business strategy.",
        price=49.99,
        is_published=True
    )

    # Modules for Course 1
    m1, _ = Module.objects.get_or_create(course=c1, title="Introduction to Scalability", order=1)
    Lesson.objects.get_or_create(module=m1, title="Horizontal vs Vertical Scaling", order=1)
    Lesson.objects.get_or_create(module=m1, title="Distributed Systems Overview", order=2)

    print("Seed data created successfully.")

if __name__ == "__main__":
    run()
