from django.shortcuts import render
from django.views.generic import TemplateView
from courses.models import Course
from users.models import User
from enrollment.models import Enrollment

def dashboard(request):
    context = {
        'total_courses': Course.objects.count(),
        'total_students': User.objects.filter(role='student').count(),
        'total_enrollments': Enrollment.objects.count(),
        'active_now': 12, # Placeholder
        'recent_courses': Course.objects.all().order_by('-created_at')[:3],
    }
    return render(request, 'core_hub/dashboard.html', context)
