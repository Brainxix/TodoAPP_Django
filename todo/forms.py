from django import forms
from .models import Tasks,Profile
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "auth-input",
            "placeholder": "Enter your username",
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "auth-input",
            "placeholder": "Enter your password",
        })
    )
class TaskForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['title', 'description', 'completed']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'completed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        
class RegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        fields= UserCreationForm.Meta.fields + ('email',)

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio','image']
        
        widgets = {
            'bio':forms.Textarea(attrs={
                'rows':4,
                'placeholder': 'Tell us about  yourself',
                'class':'form-control'
            })
        }
        
        
        labels = {
            'bio':'Your Bio'
            }
        
    
        
# class TourForm(forms.ModelForm):
#     class Meta:
#         model = Tour
#         fields = ['origin_country', 'destination_country', 'number_of_nights', 'price']
#         widgets = {
#             'origin_country': forms.TextInput(attrs={'class': 'form-control'}),
#             'destination_country': forms.TextInput(attrs={'class': 'form-control'}),
#             'number_of_nights': forms.NumberInput(attrs={'class': 'form-control'}),
#             'price': forms.NumberInput(attrs={'class': 'form-control'}),
#         }