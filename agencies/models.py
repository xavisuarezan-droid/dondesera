# agencies/models.py
from django.db import models

class Agency(models.Model):
    # ... (campos de la agencia: nombre, plan_type, etc.)
    company_name = models.CharField(max_length=255)
    
    # RELACIÓN CRÍTICA:
    # Referencia al modelo SeekerProfile en la app 'profiles'
    contacted_profiles = models.ManyToManyField(
        'profiles.SeekerProfile', 
        related_name='contacting_agencies', 
        blank=True,
        help_text="Perfiles de usuarios contactados por esta agencia."
    )
    
    def __str__(self):
        return self.company_name