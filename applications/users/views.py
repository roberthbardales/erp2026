from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.generic import View
from django.views.generic.edit import FormView

from .forms import LoginForm, UpdatePasswordForm, UserRegisterForm
from .mixins import AdministradorPermisoMixin
from .models import User
from .services import autenticar_usuario, cambiar_password, crear_usuario


class UserRegisterView(FormView):
    template_name = 'users/register.html'
    form_class = UserRegisterForm
    success_url = reverse_lazy('app_users:login')

    def form_valid(self, form):
        try:
            crear_usuario(
                form.cleaned_data['email'],
                form.cleaned_data['password1'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                occupation=form.cleaned_data['occupation'],
                gender=form.cleaned_data['gender'],
                date_birth=form.cleaned_data['date_birth'],
                phone=form.cleaned_data.get('phone', ''),
            )
        except IntegrityError:
            form.add_error('email', 'Ya existe una cuenta con este correo electrónico.')
            return self.form_invalid(form)
        return super().form_valid(form)


class LoginUser(FormView):
    template_name = 'users/login.html'
    form_class = LoginForm

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        if next_url and url_has_allowed_host_and_scheme(
            next_url,
            allowed_hosts={self.request.get_host()},
            require_https=self.request.is_secure(),
        ):
            return next_url
        return reverse('app_users:dashboard')

    def form_valid(self, form):
        user = autenticar_usuario(
            form.cleaned_data['email'],
            form.cleaned_data['password']
        )
        if user is None:
            form.add_error(None, 'Email o contraseña incorrectos.')
            return self.form_invalid(form)
        login(self.request, user)
        return super().form_valid(form)


class LogoutView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        logout(request)
        return HttpResponseRedirect(reverse('app_users:login'))


class UpdatePasswordView(LoginRequiredMixin, FormView):
    template_name = 'users/cambiar_password.html'
    form_class = UpdatePasswordForm
    success_url = reverse_lazy('app_users:login')
    login_url = reverse_lazy('app_users:login')

    def form_valid(self, form):
        usuario = self.request.user
        user = autenticar_usuario(usuario.email, form.cleaned_data['password1'])
        if user is None:
            form.add_error(None, 'La contraseña actual es incorrecta.')
            return self.form_invalid(form)

        try:
            validate_password(form.cleaned_data['password2'], user=usuario)
        except ValidationError as e:
            form.add_error('password2', e)
            return self.form_invalid(form)

        cambiar_password(usuario, form.cleaned_data['password2'])
        logout(self.request)
        messages.success(self.request, 'Contraseña actualizada correctamente. Inicia sesión de nuevo.')
        return super().form_valid(form)


class DashboardView(LoginRequiredMixin, View):
    template_name = 'users/dashboard.html'
    login_url = reverse_lazy('app_users:login')

    def get(self, request):
        return render(request, self.template_name, {'user': request.user})


class ListaUsuariosView(AdministradorPermisoMixin, View):
    template_name = 'users/lista_usuarios.html'
    login_url = reverse_lazy('app_users:login')

    def get(self, request):
        usuarios = User.objects.filter(is_active=True).exclude(is_superuser=True)
        return render(request, self.template_name, {'usuarios': usuarios})