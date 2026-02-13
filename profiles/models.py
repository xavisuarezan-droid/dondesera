# profiles/models.py
from django.db import models

class SeekerProfile(models.Model):
    # Definición de todos los campos de perfil (zona, presupuesto, solvencia, etc.)
    full_name = models.CharField(max_length=150)
    # ... otros campos ...
    
    def __str__(self):
        return self.full_name