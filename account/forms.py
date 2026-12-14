from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.forms import ValidationError

User = get_user_model()
class MyUserCreation(UserCreationForm):
    email=forms.CharField(max_length=300)
    def clean_email(self):
        email=self.cleaned_data.get("email").strip().lower()
        qs=User.objects.filter(email=email).exists()
        if qs:
            raise ValidationError("your email is duplicate")
        return email

    class Meta(UserCreationForm.Meta):
        fields=("username","email")
        
    
    
