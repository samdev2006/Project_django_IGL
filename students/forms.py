from django import forms
from .models import Student
class StudentForm(forms.ModelForm):
    class Meta : 
        model = Student
        fields = ['nom', 'email', 'filiere', 'scolarite']
        widgets = {
            'nom' : forms.TextInput(attrs= {
                'class' : 'input input-secondary w-full',
                'placeholder' : 'Nom'
            }),
            'email' : forms.TextInput(attrs= {
                'class' : 'input input-secondary w-full',
                'placeholder' : 'Email'
            }),
            'filiere' : forms.TextInput(attrs= {
                'class' : 'input input-secondary w-full',
                'placeholder' : 'filière'
            }),
            'scolarite' : forms.TextInput(attrs= {
                'class' : 'input input-secondary w-full',
                'placeholder' : 'Scolarité'
            }),
            
        }