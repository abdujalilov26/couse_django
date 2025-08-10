from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator


class UserProfile(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'admin'),
        ('student', 'student'),
        ('teacher', 'teacher'),
    )
    role = models.CharField(max_length=24, choices=ROLE_CHOICES)

    def __str__(self):
        return f'{self.first_name}, {self.role}'


class Category(models.Model):
    category_name = models.CharField(max_length=50)

    def __str__(self):
        return self.category_name


class Course(models.Model):
    course_name = models.CharField(max_length=70)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='courses')
    LEVEL_CHOICES = (
        ('beginner', 'beginner'),
        ('intermediate', 'intermediate'),
        ('advanced', 'advanced')
    )
    level = models.CharField(max_length=50, choices=LEVEL_CHOICES)
    price = models.PositiveIntegerField(null=True, blank=True)
    video = models.FileField(upload_to='course_videos/', null=True, blank=True)
    created_by = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='teachers_course')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.course_name}, {self.created_by}'


class Lesson(models.Model):
    title = models.CharField(max_length=50)
    video_url = models.FileField(upload_to='lessons/', null=True, blank=True)
    content = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')

    def __str__(self):
        return f'{self.title}, {self.course}'


class Assignment(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    VIEW_CHOICES = (
        ('easy', 'easy'),
        ('intermediate', 'intermediate'),
        ('difficult', 'difficult')
    )
    level = models.CharField(max_length=45, choices=VIEW_CHOICES)
    due_date = models.DateField()
    lesson_id = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='assignment')
    TYPE_CHOICES = (
        ('текст', 'текст'),
        ('тест', 'тест'),
        ('файл', 'файл')
    )
    types = models.CharField(max_length=50, choices=TYPE_CHOICES)
    submitted_by = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    is_active = models.BooleanField()

    def __str__(self):
        return f'{self.title}, {self.submitted_by}'


class Exam(models.Model):
    title = models.CharField(max_length=50)
    course_id = models.ForeignKey(Course, on_delete=models.CASCADE)
    questions = models.TextField()
    passing_score = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                                 MaxValueValidator(10)])
    is_active = models.BooleanField()

    def __str__(self):
        return f'{self.title}, {self.passing_score}'


class Certificate(models.Model):
    student_id = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course_id = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='course_certificate')
    issued_at = models.DateField()
    certificate_url = models.FileField(upload_to='certificates/', null=True, blank=True)

    def __str__(self):
        return f'{self.certificate_url}, {self.student_id}'


class Review(models.Model):
    user_id = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course_id = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
    comment = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.course_id}, {self.rating}'
