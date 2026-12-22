from django import forms
from app.models import *

class UserMF(forms.ModelForm):
    class Meta:
        model=User
       # fields='__all__'
        fields=['username','password','email']
        help_texts={'username':''}
        widgets={'password':forms.PasswordInput}


class profileMF(forms.ModelForm):
    class Meta:
        model=profile
        fields='__all__'
        fields=['address','profile_pic']

