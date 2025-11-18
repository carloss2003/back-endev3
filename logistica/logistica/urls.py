"""
URL configuration for logistica project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from transporte import views as transporte_views

# URLs para la interfaz web
web_urlpatterns = [
    path('', transporte_views.index, name='index'),
    path('rutas/', transporte_views.RutaListView.as_view(), name='ruta_list'),
    path('rutas/nueva/', transporte_views.RutaCreateView.as_view(), name='ruta_create'),
    path('rutas/<int:pk>/editar/', transporte_views.RutaUpdateView.as_view(), name='ruta_update'),
    path('rutas/<int:pk>/eliminar/', transporte_views.RutaDeleteView.as_view(), name='ruta_delete'),

    # URLs para Vehiculos
    path('vehiculos/', transporte_views.VehiculoListView.as_view(), name='vehiculo_list'),
    path('vehiculos/nuevo/', transporte_views.VehiculoCreateView.as_view(), name='vehiculo_create'),
    path('vehiculos/<int:pk>/editar/', transporte_views.VehiculoUpdateView.as_view(), name='vehiculo_update'),
    path('vehiculos/<int:pk>/eliminar/', transporte_views.VehiculoDeleteView.as_view(), name='vehiculo_delete'),

    # URLs para Aeronaves
    path('aeronaves/', transporte_views.AeronaveListView.as_view(), name='aeronave_list'),
    path('aeronaves/nueva/', transporte_views.AeronaveCreateView.as_view(), name='aeronave_create'),
    path('aeronaves/<int:pk>/editar/', transporte_views.AeronaveUpdateView.as_view(), name='aeronave_update'),
    path('aeronaves/<int:pk>/eliminar/', transporte_views.AeronaveDeleteView.as_view(), name='aeronave_delete'),

    # URLs para Conductores
    path('conductores/', transporte_views.ConductorListView.as_view(), name='conductor_list'),
    path('conductores/nuevo/', transporte_views.ConductorCreateView.as_view(), name='conductor_create'),
    path('conductores/<int:pk>/editar/', transporte_views.ConductorUpdateView.as_view(), name='conductor_update'),
    path('conductores/<int:pk>/eliminar/', transporte_views.ConductorDeleteView.as_view(), name='conductor_delete'),

    # URLs para Pilotos
    path('pilotos/', transporte_views.PilotoListView.as_view(), name='piloto_list'),
    path('pilotos/nuevo/', transporte_views.PilotoCreateView.as_view(), name='piloto_create'),
    path('pilotos/<int:pk>/editar/', transporte_views.PilotoUpdateView.as_view(), name='piloto_update'),
    path('pilotos/<int:pk>/eliminar/', transporte_views.PilotoDeleteView.as_view(), name='piloto_delete'),

    # URLs para Despachos
    path('despachos/', transporte_views.DespachoListView.as_view(), name='despacho_list'),
    path('despachos/nuevo/', transporte_views.DespachoCreateView.as_view(), name='despacho_create'),
    path('despachos/<int:pk>/editar/', transporte_views.DespachoUpdateView.as_view(), name='despacho_update'),
    path('despachos/<int:pk>/eliminar/', transporte_views.DespachoDeleteView.as_view(), name='despacho_delete'),
]

# URLs para la API
api_urlpatterns = [
    path('', include('transporte.urls')),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(api_urlpatterns)),
    path('', include(web_urlpatterns)),
]

