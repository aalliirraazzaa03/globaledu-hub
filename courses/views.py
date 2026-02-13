from django.shortcuts import render, get_object_or_404
from .models import Course, Category

def course_list(request):
    courses = Course.objects.filter(is_published=True)
    categories = Category.objects.all()
    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'categories': categories
    })

def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    return render(request, 'courses/course_detail.html', {'course': course})
