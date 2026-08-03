# Avances

Bitácora de avances del proyecto **ERP 2026**.

## 2026-08-02

### Autenticación y usuarios

- Modelo `User` personalizado: `email` como `USERNAME_FIELD`, sin campo `username`. Roles (`ADMINISTRADOR` a `PROVEEDOR`) y género como constantes en el modelo.
- Registro público de usuarios (excluye rol `ADMINISTRADOR`), login con `?next=` validado (sin open redirect), logout solo POST, cambio de contraseña (rechaza igual a la actual y fuerza re-login).
- Admin de Django adaptado al modelo personalizado (`CustomUserCreationForm`/`CustomUserChangeForm`).
- Mixin `AdministradorPermisoMixin`: acceso solo-admin por `is_superuser` o `occupation == ADMINISTRADOR`.

### Ajustes de entorno

- Desactivada la validación de contraseñas (`AUTH_PASSWORD_VALIDATORS = []`) para facilitar las pruebas.

## Pendientes

- Módulos de negocio (ventas, compras, almacén, etc.).
- Tests (archivos `tests.py` vacíos).
