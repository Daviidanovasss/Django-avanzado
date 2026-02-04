from django.shortcuts import render
from rest_framework.exceptions import PermissionDenied
from rest_framework import generics, permissions, authentication
from users.models import Donation
from users.serializer import DonationSerializer

class BaseEmpleadoDonationView(generics.GenericAPIView):
    queryset = Donation.objects.all()
    serializer_class = DonationSerializer
    authentication_classes = [authentication.SessionAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def check_empleado(self):
        user = self.request.user
        if not user.groups.filter(name=["Empleados", "Admins"]).exists():
            raise PermissionDenied("No tienes permiso para esta acción")

class EmpleadoDonationListView(BaseEmpleadoDonationView, generics.ListAPIView):
    pass

class EmpleadoDonationUpdateView(BaseEmpleadoDonationView, generics.UpdateAPIView):
    pass

class EmpleadoDonationDetailView(BaseEmpleadoDonationView, generics.RetrieveAPIView):
    pass