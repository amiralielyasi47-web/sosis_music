from django import forms
from .models import musics
class musicsForm(forms.ModelForm):
    class Meta:
        model=musics
        fields="__all__"
 
    