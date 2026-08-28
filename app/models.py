from django.db import models



class student(models.Model):
    name=models.CharField(max_length=200)
    age=models.IntegerField()
    email=models.EmailField(unique=True)

    def __str__(self):
        return self.name
