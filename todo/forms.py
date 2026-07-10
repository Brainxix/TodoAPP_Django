from django import forms
from .models import Tasks

class TaskForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['title', 'description', 'completed']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'completed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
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