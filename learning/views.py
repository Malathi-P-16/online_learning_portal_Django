from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, DetailView

from .models import Course, Enrollment


class CourseListView(ListView):
    model = Course
    template_name = 'learning/course_list.html'
    context_object_name = 'courses'


class CourseDetailView(DetailView):
    model = Course
    template_name = 'learning/course_detail.html'
    context_object_name = 'course'


@login_required
def enroll_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    Enrollment.objects.get_or_create(user=request.user, course=course)
    return render(request, 'learning/enroll_success.html', {'course': course})


@login_required
def my_enrollments(request):
    enrollments = Enrollment.objects.select_related('course').filter(user=request.user)
    return render(request, 'learning/my_enrollments.html', {'enrollments': enrollments})
