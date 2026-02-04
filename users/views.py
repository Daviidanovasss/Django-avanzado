from django.shortcuts import render
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from rest_framework.authentication import SessionAuthentication
from rest_framework.response import Response
from users.models import Donation
from users.serializer import DonationSerializer

@api_view(['GET'])
@authentication_classes([SessionAuthentication])
@permission_classes([IsAuthenticated])
def mi_historial_donaciones(request):
    donaciones = Donation.objects.filter(donated_by=request.user)
    serializer = DonationSerializer(donaciones, many=True)
    def check_user(self):
        user = self.request.user
        if not user.groups.filter(name=['Usuarios', 'Empleados', 'Admins']).exists():
            raise PermissionDenied("No tienes permiso para esta acción")
        return Response(serializer.data)