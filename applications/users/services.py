from django.contrib.auth import authenticate

from .models import User


def crear_usuario(email, password, **extra_fields):
    return User.objects.create_user(email, password, **extra_fields)


def autenticar_usuario(email, password):
    return authenticate(email=email, password=password)


def cambiar_password(usuario, nueva_password):
    usuario.set_password(nueva_password)
    usuario.save(update_fields=['password'])
    return usuario
