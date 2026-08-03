# AGENTS.md

App Django 3.2.25 / Python 3.10 (Windows + PowerShell). Esqueleto de ERP: modelo de usuario personalizado, sin módulos de negocio todavía.

## Comandos (Windows / PowerShell)

Ejecuta todo a través del venv local — `python`/`django-admin` NO están en PATH:

- `.\venv\Scripts\python.exe manage.py check`
- `.\venv\Scripts\python.exe manage.py makemigrations --check --dry-run`
- `.\venv\Scripts\python.exe manage.py runserver`
- `activar.bat` activa el venv para una shell interactiva.

`git` NO está en PATH en este entorno; el repo sigue siendo un repo git (`.git/` presente) pero las operaciones de git fallarán desde la shell aquí.

## Entorno

- Los ajustes se cargan desde `.env` en la raíz del repo vía `django-environ` (`erp2026/settings.py`). `.env` está en `.gitignore`; `.env.example` muestra las variables requeridas: `SECRET_KEY`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` (las demás tienen valores por defecto). Sin `.env` no funciona nada.
- La BD es **PostgreSQL** en localhost (motor `postgresql_psycopg2`), no SQLite. `manage.py test` crea/necesita una BD `test_*` en ese servidor, así que Postgres debe estar corriendo.
- `DEBUG`/`ALLOWED_HOSTS` vienen de `.env`. `manage.py check` y los smoke tests vía `django.test.Client` necesitan `HTTP_HOST='localhost'` o que ALLOWED_HOSTS incluya `testserver` (el ALLOWED_HOSTS por defecto de `.env` no lo incluye).

## Arquitectura

- Las apps propias viven en el paquete `applications/`; solo existen `users` y `home`. `home` es un stub (landing `TemplateView`).
- `AUTH_USER_MODEL = 'users.User'` (`applications/users/models.py`): **el email es `USERNAME_FIELD`, NO existe el campo `username`.** `REQUIRED_FIELDS = ['first_name', 'last_name']`.
- Las plantillas compartidas viven en el directorio raíz `templates/` (`base.html` + `include/header.html`, `include/footer.html`); Tailwind se carga por CDN en `base.html` — sin paso de build, sin tooling de node.
- Los textos visibles al usuario y los comentarios del código están en español (`es-pe`). Mantén esa convención.
- Nombre de marca usado en las plantillas: "ERP 2026".

## Reglas no obvias a preservar

- Nunca referencies `username` en este modelo. Los `UserAdmin`/`UserCreationForm` por defecto de Django crashean con este modelo — usa los formularios personalizados de `applications/users/admin.py` (`CustomUserCreationForm`/`CustomUserChangeForm`), que excluyen `username` e incluyen `email`, `first_name`, `last_name`, `occupation`, `gender`.
- `create_superuser` asigna `occupation=ADMINISTRADOR` ('00') automáticamente (`applications/users/managers.py`).
- El acceso solo-admin está protegido por `AdministradorPermisoMixin` (`applications/users/mixins.py`), que permite `is_superuser` O `occupation == '00'`. Un superusuario cuya `occupation` se asignó antes de esa corrección debe actualizarse manualmente.
- El formulario público de registro excluye a propósito la opción de ocupación `ADMINISTRADOR`.
- El login respeta un parámetro `?next=` validado (`LoginUser.get_success_url` usa `url_has_allowed_host_and_scheme`); `login.html` envía un input oculto `next`. Mantén la validación — si no, hay open redirect.
- `UpdatePasswordForm.clean()` rechaza que la nueva contraseña sea igual a la actual.
- Las constantes de rol viven en el modelo `User` (p. ej. `User.ADMINISTRADOR`) y se referencian desde views/mixins/forms en lugar de strings mágicos (solo las plantillas usan el `'00'` crudo).
- No existen tests todavía (los archivos `tests.py` están vacíos).
