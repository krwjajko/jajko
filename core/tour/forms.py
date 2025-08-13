from django import forms
from .models import Photo


class PhotоForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['title',
                  'author',
                  'description',
                  'image']




