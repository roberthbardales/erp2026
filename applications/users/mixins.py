from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied

from .models import User


class AdministradorPermisoMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return super().dispatch(request, *args, **kwargs)
        if not (request.user.is_superuser or request.user.occupation == User.ADMINISTRADOR):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)