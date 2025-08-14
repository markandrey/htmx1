from django import forms
from django.core.validators import RegexValidator
from .models import Contact  # Импортируем модель


class NewContactForm(forms.ModelForm):
    class Meta:
        model = Contact  # Указываем связанную модель
        fields = ['first_name', 'last_name', 'phone', 'email']  # Поля модели для формы

        # Дополнительные настройки
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'First Name',
                'required': True
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Last Name'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'pattern': '\+?[\d\s\-\(\)]{7,}',
                'title': 'Phone number (e.g. +1234567890)'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email'
            })
        }

        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name'
        }

        error_messages = {
            'email': {
                'invalid': 'Please enter a valid email address'
            }
        }

    # Добавляем валидатор для телефона
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['phone'].validators.append(
            RegexValidator(
                regex=r'^\+?[\d\s\-\(\)]{7,}$',
                message="Enter a valid phone number"
            )
        )
        