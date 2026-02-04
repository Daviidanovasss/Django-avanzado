from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from empleados.views.vistasAdminsDonations import (DonationListAdminView, DonationDetailAdminView,
                    DonationCreateAdminView, DonationUpdateDeleteAdminView)

from empleados.views.vistasAdminsEmpleados import (EmpleadoListAdminView, EmpleadoDetailAdminView, 
                    EmpleadoCreateAdminView, EmpleadoUpdateDeleteAdminView)

from empleados.views.vistasAdminsUser import UsuarioAdminViewSet

from empleados.views.vistasEmpleadosDonation import (EmpleadoDonationListView, EmpleadoDonationUpdateView, 
                    EmpleadoDonationDetailView)

from empleados.views.vistasEmpleadosUser import (EmpleadoUserListView, EmpleadoUserUpdateView, 
                    EmpleadoUserDetailView, EmpleadoUserCreateView)


router = DefaultRouter()
router.register(r'admin/usuarios', UsuarioAdminViewSet)

urlpatterns = [
    # TOKEN
    path('admin/token', obtain_auth_token, name='api_token_auth'),
    # ADMINS --> USUARIOS
    path('', include(router.urls)),

    # EMPLEADOS --> EMPLEADOS
    path('empleados', EmpleadoListAdminView.as_view(), name='empleado-list'),
    path('empleados/<int:pk>/', EmpleadoDetailAdminView.as_view(), name='empleado-detail'),
    path('empleados/crear/', EmpleadoCreateAdminView.as_view(), name='empleado-create'),
    path('empleados/<int:pk>/editar/', EmpleadoUpdateDeleteAdminView.as_view(), name='empleado-update-delete'),

    #  EMPLEADOS --> USUARIOS 
    path('empleados/usuarios/', EmpleadoUserListView.as_view(), name='empleado-user-list'),
    path('empleados/usuarios/<int:pk>/', EmpleadoUserDetailView.as_view(), name='empleado-user-detail'),
    path('empleados/usuarios/crear/', EmpleadoUserCreateView.as_view(), name='empleado-user-create'),
    path('empleados/usuarios/<int:pk>/editar/', EmpleadoUserUpdateView.as_view(), name='empleado-user-update'),

    #  EMPLEADOS --> DONACIONES 
    path('empleados/donaciones/', EmpleadoDonationListView.as_view(), name='empleado-donation-list'),
    path('empleados/donaciones/<int:pk>/', EmpleadoDonationDetailView.as_view(), name='empleado-donation-detail'),
    path('empleados/donaciones/<int:pk>/editar/', EmpleadoDonationUpdateView.as_view(), name='empleado-donation-update'),

    #  ADMINS --> DONACIONES 
    path('admin/donaciones/', DonationListAdminView.as_view(), name='donation-list'),
    path('admin/donaciones/<int:pk>/', DonationDetailAdminView.as_view(), name='donation-detail'),
    path('admin/donaciones/crear/', DonationCreateAdminView.as_view(), name='donation-create'),
    path('admin/donaciones/<int:pk>/editar/', DonationUpdateDeleteAdminView.as_view(), name='donation-update-delete'),
]
