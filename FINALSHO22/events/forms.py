from django import forms
from .models import EventRegistration


class RegistrationForm(forms.ModelForm):
    class Meta:
        model = EventRegistration
        fields = ['full_name', 'email', 'age', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

    def clean_full_name(self):
        user_fullname = self.cleaned_data.get('full_name')

        if len(user_fullname) < 5:
            raise forms.ValidationError(
                'Name should contain at least 5 characters.'
            )

        return user_fullname

    def clean_email(self):
        user_email = self.cleaned_data.get('email')

        if not user_email.endswith('@gmail.com'):
            raise forms.ValidationError(
                'Please use a valid Gmail account.'
            )

        return user_email

    def clean_age(self):
        user_age = self.cleaned_data.get('age')

        if user_age < 18:
            raise forms.ValidationError(
                'Registrant must be at least 18 years old.'
            )

        return user_age

    def clean_password(self):
        user_password = self.cleaned_data.get('password')

        if len(user_password) < 8:
            raise forms.ValidationError(
                'Password should be 8 characters or more.'
            )

        return user_password