from django.db import models

class Employe(models.Model):
    nom= models.CharField(max_length=30)
    prenom = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    poste = models.CharField(max_length=100)
    salaire = models.DecimalField(max_digits=100, decimal_places=2)

    def __str__(self):
        return self.nom 
