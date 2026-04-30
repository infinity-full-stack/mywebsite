from django import forms
from .models import New

class NewForm(forms.ModelForm):
    class Meta:
        model = New
        exclude = ['views']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control',
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
        }
        labels = {
            'name': 'Sarlavha',
            'text': 'Yangilik matni',
            'date': 'Sana',
            'image': 'Rasm',
            'category': 'Kategoriya'
        }