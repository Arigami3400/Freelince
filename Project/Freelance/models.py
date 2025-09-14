from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MinValueValidator, MaxValueValidator


class Skill(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Network(models.Model):
    name = models.CharField(max_length=32)
    social_link = models.URLField()

    def __str__(self):
        return self.social_link


ROLE_CHOICES = (
('Freelancer', 'Freelancer'),
('Client', 'Client'),


)

class User(AbstractUser):
    bio = models.TextField(max_length=100, )
    avatar = models.ImageField(upload_to='avatar')
    skills = models.ManyToManyField(Skill)
    social_link = models.ForeignKey(Network, on_delete=models.CASCADE, null=True, blank=True)
    role = models.CharField(choices=ROLE_CHOICES, max_length=30)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'

class Category(models.Model):
    name = models.CharField(max_length=30)

    def __str__(self):
        return self.name

STATUS_CHOICES = (
('open', 'open'),
('in_progress', 'in_progress'),
('completed', 'completed'),
('cancelled', 'cancelled'),
)

class Project(models.Model):
    title = models.CharField(max_length=70)
    description = models.TextField()
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    deadline = models.DateField()
    status = models.CharField(choices=STATUS_CHOICES, max_length=30)
    Category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    project_skills = models.ManyToManyField(Skill)
    client = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.title}, {self.status}'


class Offer(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    proposed_budget = models.DecimalField(max_digits=10, decimal_places=2)
    proposed_deadline = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.project} {self.freelancer}'

class Review(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)
    target = models.IntegerField()
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])




