from django.db import models

# Create your models here.

class User(models.Model):
    user_type = (('S', 'Student'), ('T', 'Teacher'))
    username = models.CharField(max_length=20, primary_key=True)
    password = models.CharField(max_length=20)
    firstname = models.CharField(max_length=50)
    middlename = models.CharField(max_length=50, null=True)
    lastname = models.CharField(max_length=50)
    type = models.CharField(max_length=1, choices=user_type, default='S')

    def __str__(self):
        middle = f'{self.middlename}' if self.middlename else ""
        return f'{self.firstname} {middle} {self.lastname}'
class Student(User):
    course = models.CharField(max_length=50)
    year = models.IntegerField(default=1)
    department = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.firstname} {self.lastname} ({self.course})"

class Specialization(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Teacher(User):
    specializations = models.ManyToManyField(Specialization, related_name='specialist_teachers')
    age = models.IntegerField()

    def __str__(self):
        return f"Teacher: {self.firstname} {self.lastname}"
