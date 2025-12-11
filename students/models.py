from django.db import models
# Create your models here.
class Student(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    filiere = models.CharField(max_length=100)
    scolarite = models.DecimalField(max_digits=100, decimal_places=2)
    
    
    def __str__(self):
        return self.nom