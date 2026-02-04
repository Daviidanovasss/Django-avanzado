from django.shortcuts import render
from rest_framework.exceptions import PermissionDenied
from rest_framework import generics, permissions, authentication
from users.models import User
from users.serializer import UserSerializer

class BaseEmpleadoUserView(generics.GenericAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = [authentication.SessionAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def check_empleado(self):
        user = self.request.user
        if not user.groups.filter(name=["Empleados", "Admins"]).exists():
            raise PermissionDenied("No tienes permiso para esta acción")

class EmpleadoUserListView(BaseEmpleadoUserView, generics.ListAPIView):
    pass

class EmpleadoUserCreateView(BaseEmpleadoUserView, generics.CreateAPIView):
    pass

class EmpleadoUserUpdateView(BaseEmpleadoUserView, generics.UpdateAPIView):
    pass

class EmpleadoUserDetailView(BaseEmpleadoUserView, generics.RetrieveAPIView):
    pass