# photos/forms.py
from django import forms
from .models import Photo  # Use the Photo model from the models file

class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['image', 'description']
