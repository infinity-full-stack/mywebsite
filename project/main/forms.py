from django import forms
from .models import New, Category, Comment
from datetime import datetime
from django.core.exceptions import ValidationError


class NewForm(forms.ModelForm):
    class Meta:
        model = New
        exclude = ['views_count']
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
            'video': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'rating': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 10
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
            'video': 'Video',
            'rating': 'Reyting (1-10)',
            'category': 'Kategoriya'
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if len(name) < 5:
            raise ValidationError("Sarlavha kamida 5 ta harfdan iborat bo'lishi kerak")
        return name

    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date and date.year > datetime.now().year:
            raise ValidationError("Kelajakdagi sana kiritilmasligi kerak")
        return date


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Kategoriya nomi',
                'class': 'form-control',
            }),
        }
        labels = {
            'name': 'Nomi',
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if len(name) < 2:
            raise ValidationError("Kategoriya nomi kamida 2 ta harfdan iborat bo'lishi kerak")
        return name


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'id': 'myTextarea'
            })
        }
