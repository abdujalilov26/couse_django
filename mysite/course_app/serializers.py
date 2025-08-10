from rest_framework import serializers
from .models import *


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']



class CourseListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'course_name', 'category', 'price']


class CourseDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['course_name', 'description', 'category',
                  'level', 'price', 'video','created_by', 'created_at', 'updated_at']


class LessonListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id', 'title', 'video_url', 'course']


class LessonDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['title', 'video_url', 'content', 'course']


class AssignmentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'title', 'level', 'is_active']


class AssignmentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['title', 'description', 'level', 'due_date',
                  'lesson_id', 'types', 'submitted_by', 'is_active']


class ExamListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'title', 'course_id', 'is_active']


class ExamDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['title', 'course_id', 'questions', 'passing_score', 'is_active']



class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = "__all__"


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['user_id', 'course_id', 'rating', 'comment']