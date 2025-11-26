from django.db import models

class CustomerRegistration(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.name
