from rest_framework import routers
from .views import *
from django.urls import path, include


router = routers.SimpleRouter()
router.register(r'user', UserProfileViewSet, basename='user')
router.register(r'category', CategoryViewSet, basename='category')
router.register(r'course', CourseViewSet, basename='course')
router.register(r'lesson', LessonViewSet, basename='Lesson')
router.register(r'assignment', AssignmentViewSet, basename='assignment')
router.register(r'exam', ExamViewSet, basename='exam')
router.register(r'certificate', CertificateViewSet, basename='certificate')
router.register(r'review', ReviewViewSet, basename='review')


urlpatterns = [
    path('', include(router.urls))
]

