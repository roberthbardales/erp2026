from django import forms
from django.contrib.auth.password_validation import validate_password

from .models import User

INPUT_CLASS = (
    'w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm '
    'text-slate-900 placeholder-slate-400 focus:border-blue-600 '
    'focus:outline-none focus:ring-2 focus:ring-blue-600/25'
)


class UserRegisterForm(forms.Form):
    email = forms.EmailField(
        label='Correo electrónico',
        widget=forms.EmailInput(attrs={'class': INPUT_CLASS, 'placeholder': 'correo@ejemplo.com'})
    )
    first_name = forms.CharField(
        label='Nombres',
        max_length=50,
        widget=forms.TextInput(attrs={'class': INPUT_CLASS, 'placeholder': 'Nombres'})
    )
    last_name = forms.CharField(
        label='Apellidos',
        max_length=50,
        widget=forms.TextInput(attrs={'class': INPUT_CLASS, 'placeholder': 'Apellidos'})
    )
    occupation = forms.ChoiceField(
        label='Ocupación',
        choices=[(key, value) for key, value in User.OCCUPATION_CHOICES if key != User.ADMINISTRADOR],
        widget=forms.Select(attrs={'class': INPUT_CLASS})
    )
    gender = forms.ChoiceField(
        label='Género',
        choices=User.GENDER_CHOICES,
        widget=forms.Select(attrs={'class': INPUT_CLASS})
    )
    phone = forms.CharField(
        label='Celular',
        max_length=15,
        required=False,
        widget=forms.TextInput(attrs={'class': INPUT_CLASS, 'placeholder': 'Ej. 987 654 321'})
    )
    date_birth = forms.DateField(
        label='Fecha de nacimiento',
        required=False,
        widget=forms.DateInput(attrs={'class': INPUT_CLASS, 'type': 'date'})
    )
    password1 = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={'class': INPUT_CLASS})
    )
    password2 = forms.CharField(
        label='Confirmar contraseña',
        widget=forms.PasswordInput(attrs={'class': INPUT_CLASS})
    )

    def clean_email(self):
        email = self.cleaned_data['email']
        email = User.objects.normalize_email(email)
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Ya existe una cuenta con este correo electrónico.')
        return email

    def clean_password1(self):
        password1 = self.cleaned_data.get('password1')
        if password1:
            user = User(
                email=self.cleaned_data.get('email', ''),
                first_name=self.cleaned_data.get('first_name', ''),
                last_name=self.cleaned_data.get('last_name', ''),
            )
            validate_password(password1, user=user)
        return password1

    def clean_occupation(self):
        occupation = self.cleaned_data['occupation']
        if occupation == User.ADMINISTRADOR:
            raise forms.ValidationError('No puedes registrarte con el rol Administrador.')
        return occupation

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError('Las contraseñas no coinciden.')
        return password2


class LoginForm(forms.Form):
    email = forms.EmailField(
        label='Correo electrónico',
        widget=forms.EmailInput(attrs={'class': INPUT_CLASS, 'placeholder': 'correo@ejemplo.com'})
    )
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={'class': INPUT_CLASS})
    )


class UpdatePasswordForm(forms.Form):
    password1 = forms.CharField(
        label='Contraseña actual',
        widget=forms.PasswordInput(attrs={'class': INPUT_CLASS})
    )
    password2 = forms.CharField(
        label='Nueva contraseña',
        widget=forms.PasswordInput(attrs={'class': INPUT_CLASS})
    )
    password3 = forms.CharField(
        label='Confirmar nueva contraseña',
        widget=forms.PasswordInput(attrs={'class': INPUT_CLASS})
    )

    def clean(self):
        cleaned = super().clean()
        password1 = cleaned.get('password1')
        password2 = cleaned.get('password2')
        password3 = cleaned.get('password3')
        if password2 and password3 and password2 != password3:
            self.add_error('password3', 'Las contraseñas no coinciden.')
        if password2 and password1 and password2 == password1:
            self.add_error('password2', 'La nueva contraseña debe ser diferente a la actual.')
        return cleaned
