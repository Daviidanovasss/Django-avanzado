from django.shortcuts import render
from rest_framework.exceptions import PermissionDenied
from rest_framework import permissions, authentication, generics
from empleados.models import Empleado
from empleados.serializer import EmpleadoSerializer

# Create your views here.

class BaseAdminEmpleadoView(generics.GenericAPIView):
    queryset = Empleado.objects.all()
    serializer_class = EmpleadoSerializer
    authentication_classes = [authentication.SessionAuthentication, authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def check_admin(self):
        user = self.request.user
        if not user.groups.filter(name="Admins").exists():
            raise PermissionDenied("No tienes permiso para esta acción")


class EmpleadoListAdminView(BaseAdminEmpleadoView, generics.ListAPIView):
    pass

class EmpleadoDetailAdminView(BaseAdminEmpleadoView, generics.RetrieveAPIView):
    pass

class EmpleadoCreateAdminView(BaseAdminEmpleadoView, generics.CreateAPIView):
    pass

class EmpleadoUpdateDeleteAdminView(BaseAdminEmpleadoView, generics.RetrieveUpdateDestroyAPIView):
    pass