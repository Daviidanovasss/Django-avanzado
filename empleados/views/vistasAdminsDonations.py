from django.shortcuts import render
from rest_framework.exceptions import PermissionDenied
from rest_framework import permissions, authentication, generics
from users.models import Donation
from users.serializer import DonationSerializer

class BaseAdminDonationView(generics.GenericAPIView):
    queryset = Donation.objects.all()
    serializer_class = DonationSerializer
    authentication_classes = [authentication.SessionAuthentication, authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def check_admin(self):
        user = self.request.user
        if not user.groups.filter(name="Admins").exists():
            raise PermissionDenied("No tienes permiso para esta acción")



class DonationListAdminView(BaseAdminDonationView, generics.ListAPIView):
    pass

class DonationDetailAdminView(BaseAdminDonationView, generics.RetrieveAPIView):
    pass

class DonationCreateAdminView(BaseAdminDonationView, generics.CreateAPIView):
    pass

class DonationUpdateDeleteAdminView(BaseAdminDonationView, generics.RetrieveUpdateDestroyAPIView):
    pass