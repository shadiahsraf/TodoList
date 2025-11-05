from django import forms
from .models import TodoItem
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class TodoForm(forms.ModelForm):
    class Meta:
        model = TodoItem
        fields = ['title', 'importance', 'due_date', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Add new task...'}),
            'importance': forms.Select(attrs={'class': 'form-select'}),
            
        }

class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        help_text=None
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        help_text=None
    )

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
        help_texts = {field: "" for field in fields}
