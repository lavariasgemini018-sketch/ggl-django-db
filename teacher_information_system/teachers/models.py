from django.db import models

class Teacher(models.Model):
    first_name = models.CharField(max_length=80)
    middle_name = models.CharField(max_length=80, blank=True)
    last_name = models.CharField(max_length=150)
    age = models.PositiveSmallIntegerField()
    email = models.EmailField(unique=True)
    subject = models.CharField(max_length=80)
    teacher_id = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.teacher_id} - {self.first_name} {self.last_name}"
