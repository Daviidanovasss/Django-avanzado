from django.urls import path
from users.views import mi_historial_donaciones

urlpatterns = [
    path('mis-donaciones/', mi_historial_donaciones, name='mi-historial-donaciones'),
]