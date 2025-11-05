from django.db import models

class Employee(models.Model):
    emp_id=models.CharField(max_length=100)
    emp_name=models.CharField(max_length=100)
    designation=models.CharField(max_length=100)
    leave=models.CharField(max_length=50,blank=True)

    def __str__(self):
        return self.emp_name
