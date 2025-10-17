from django import forms
from .models import Employe


class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = ['nom', 'prenom', 'email', 'poste', 'salaire']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'input input-bordered w-full max-w-xs'}),
            'email': forms.EmailInput(attrs={'class': 'input input-bordered w-full max-w-xs'}),
            'poste': forms.TextInput(attrs={'class': 'input input-bordered w-full max-w-xs'}),
            'salaire': forms.NumberInput(attrs={'class': 'input input-bordered w-full max-w-xs'}),
        }
