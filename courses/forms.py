from django import forms
from .models import Course


class CourseForm(forms.ModelForm):
    title = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Kurs nomi'})
    )
    description = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Kurs haqida'})
    )

    class Meta:
        model = Course
        fields = ('title', 'description')