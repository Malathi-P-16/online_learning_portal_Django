from django.urls import path
from .views import CourseListView, CourseDetailView, enroll_course, my_enrollments


urlpatterns = [
    path('', CourseListView.as_view(), name='course_list'),
    path('course/<int:pk>/', CourseDetailView.as_view(), name='course_detail'),
    path('course/<int:pk>/enroll/', enroll_course, name='enroll_course'),
    path('my-enrollments/', my_enrollments, name='my_enrollments'),
]
