from django.shortcuts import render
from rest_framework import viewsets, permissions, authentication
from users.models import User
from users.serializer import UserSerializer


class UsuarioAdminViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = [authentication.SessionAuthentication]
    permission_classes = [permissions.DjangoModelPermissions]