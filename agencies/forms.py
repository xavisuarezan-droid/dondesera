# agencies/forms.py
from django import forms
from .models import Agency

class AgencyRegistrationForm(forms.ModelForm):
    """
    Formulario para el registro inicial de una Agencia.
    """
    class Meta:
        model = Agency
        fields = ['company_name', 'cif', 'plan_type'] 
        # Añade más campos según lo que definiste en agencies/models.py