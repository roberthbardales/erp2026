from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .managers import UserManager


class User(AbstractBaseUser, PermissionsMixin):
    ADMINISTRADOR = '00'
    GERENTE = '01'
    VENTAS = '02'
    COMPRAS = '03'
    ALMACEN = '04'
    CAJA = '05'
    CONTABILIDAD = '06'
    RRHH = '07'
    PRODUCCION = '08'
    SOPORTE = '09'
    ANALISTA = '10'
    CLIENTE = '11'
    PROVEEDOR = '12'

    VARON = 'M'
    MUJER = 'F'
    OTRO = 'O'

    OCCUPATION_CHOICES = (
        (ADMINISTRADOR, 'Administrador'),
        (GERENTE, 'Gerente'),
        (VENTAS, 'Ventas'),
        (COMPRAS, 'Compras'),
        (ALMACEN, 'Almacén'),
        (CAJA, 'Caja / Facturación'),
        (CONTABILIDAD, 'Contabilidad'),
        (RRHH, 'Recursos Humanos'),
        (PRODUCCION, 'Producción'),
        (SOPORTE, 'Soporte / TI'),
        (ANALISTA, 'Analista / Reportes'),
        (CLIENTE, 'Cliente'),
        (PROVEEDOR, 'Proveedor'),
    )

    GENDER_CHOICES = (
        (VARON, 'Masculino'),
        (MUJER, 'Femenino'),
        (OTRO, 'Otro'),
    )

    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    occupation = models.CharField(max_length=2, choices=OCCUPATION_CHOICES, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    date_birth = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self):
        return f'{self.first_name} {self.last_name}'.strip() or self.email