from django import forms
from .models import Student
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm

class EmailLoginForm(AuthenticationForm):
    username = forms.EmailField(label="Email")




class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')

class StudentForm(forms.ModelForm):
    
    
    class Meta:
        model = Student
        fields = ['name', 'age', 'email', 'classroom', 'custom_classroom']


        widgets = {
            "classroom": forms.Select(attrs={"class": "form-control"}),
            "custom_classroom": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter classroom if not listed"
            }),
        }


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['classroom'].empty_label = "Select Classroom"



    def clean_age(self):  
        age = self.cleaned_data.get('age')
        if age < 18:
            raise forms.ValidationError('Age must be 18 above ')
        return age
    
    def clean(self):
        cleaned_data = super().clean()
        name = cleaned_data.get('name')
        email = cleaned_data.get('email')
        


        if name and email and name.lower() in email.lower():
            raise forms.ValidationError(
                "name should not be part of email"
            )

        
