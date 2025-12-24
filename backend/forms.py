from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UnifieldUserForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=True, help_text='Required.')
    last_name = forms.CharField(max_length=30, required=True, help_text='Required.')
    email = forms.EmailField(max_length=254, required=True, help_text='Required. Enter a valid email address.')
    is_admin = forms.BooleanField(required=False, initial=False, label='Admin Status', help_text='Check this box if the user should have admin privileges.')

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email', 'is_admin')

    def save(self, commit=True):
        User = super().save(commit=False)
        User.first_name = self.cleaned_data['first_name']
        User.last_name = self.cleaned_data['last_name']
        User.email = self.cleaned_data['email']
        User.is_staff = self.cleaned_data['is_admin']
        if commit:
            User.save()
        return User
        
        
        
        