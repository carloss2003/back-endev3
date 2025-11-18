from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.db.models import Q # Importar Q para búsquedas complejas
from rest_framework import viewsets, permissions

from .models import Ruta, Vehiculo, Aeronave, Conductor, Piloto, Despacho
from .serializers import (
    RutaSerializer, VehiculoSerializer, AeronaveSerializer,
    ConductorSerializer, PilotoSerializer, DespachoSerializer
)

# Vista para la página de inicio
def index(request):
    context = {
        'ruta_count': Ruta.objects.count(),
        'vehiculo_count': Vehiculo.objects.count(),
        'aeronave_count': Aeronave.objects.count(),
        'conductor_count': Conductor.objects.count(),
        'piloto_count': Piloto.objects.count(),
        'despacho_count': Despacho.objects.count(),
    }
    return render(request, 'transporte/index.html', context)

# Vistas CRUD para Ruta
class RutaListView(ListView):
    model = Ruta
    template_name = 'transporte/ruta_list.html'
    context_object_name = 'rutas'

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        tipo_transporte_filter = self.request.GET.get('tipo_transporte')

        if search_query:
            queryset = queryset.filter(
                Q(origen__icontains=search_query) |
                Q(destino__icontains=search_query)
            )
        
        if tipo_transporte_filter:
            queryset = queryset.filter(tipo_transporte=tipo_transporte_filter)
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        context['tipo_transporte_filter'] = self.request.GET.get('tipo_transporte', '')
        context['tipo_transporte_choices'] = Ruta.TIPO_TRANSPORTE_CHOICES
        return context

class RutaCreateView(CreateView):
    model = Ruta
    fields = '__all__'
    template_name = 'transporte/ruta_form.html'
    success_url = reverse_lazy('ruta_list')

class RutaUpdateView(UpdateView):
    model = Ruta
    fields = '__all__'
    template_name = 'transporte/ruta_form.html'
    success_url = reverse_lazy('ruta_list')

class RutaDeleteView(DeleteView):
    model = Ruta
    template_name = 'transporte/ruta_confirm_delete.html'
    success_url = reverse_lazy('ruta_list')

# Vistas CRUD para Vehiculo
class VehiculoListView(ListView):
    model = Vehiculo
    template_name = 'transporte/vehiculo_list.html'
    context_object_name = 'vehiculos'

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')

        if search_query:
            queryset = queryset.filter(
                Q(patente__icontains=search_query) |
                Q(tipo_vehiculo__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        return context

class VehiculoCreateView(CreateView):
    model = Vehiculo
    fields = '__all__'
    template_name = 'transporte/vehiculo_form.html'
    success_url = reverse_lazy('vehiculo_list')

class VehiculoUpdateView(UpdateView):
    model = Vehiculo
    fields = '__all__'
    template_name = 'transporte/vehiculo_form.html'
    success_url = reverse_lazy('vehiculo_list')

class VehiculoDeleteView(DeleteView):
    model = Vehiculo
    template_name = 'transporte/vehiculo_confirm_delete.html'
    success_url = reverse_lazy('vehiculo_list')

# Vistas CRUD para Aeronave
class AeronaveListView(ListView):
    model = Aeronave
    template_name = 'transporte/aeronave_list.html'
    context_object_name = 'aeronaves'

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')

        if search_query:
            queryset = queryset.filter(
                Q(matricula__icontains=search_query) |
                Q(tipo_aeronave__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        return context

class AeronaveCreateView(CreateView):
    model = Aeronave
    fields = '__all__'
    template_name = 'transporte/aeronave_form.html'
    success_url = reverse_lazy('aeronave_list')

class AeronaveUpdateView(UpdateView):
    model = Aeronave
    fields = '__all__'
    template_name = 'transporte/aeronave_form.html'
    success_url = reverse_lazy('aeronave_list')

class AeronaveDeleteView(DeleteView):
    model = Aeronave
    template_name = 'transporte/aeronave_confirm_delete.html'
    success_url = reverse_lazy('aeronave_list')

# Vistas CRUD para Conductor
class ConductorListView(ListView):
    model = Conductor
    template_name = 'transporte/conductor_list.html'
    context_object_name = 'conductores'

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')

        if search_query:
            queryset = queryset.filter(
                Q(nombre__icontains=search_query) |
                Q(rut__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        return context

class ConductorCreateView(CreateView):
    model = Conductor
    fields = '__all__'
    template_name = 'transporte/conductor_form.html'
    success_url = reverse_lazy('conductor_list')

class ConductorUpdateView(UpdateView):
    model = Conductor
    fields = '__all__'
    template_name = 'transporte/conductor_form.html'
    success_url = reverse_lazy('conductor_list')

class ConductorDeleteView(DeleteView):
    model = Conductor
    template_name = 'transporte/conductor_confirm_delete.html'
    success_url = reverse_lazy('conductor_list')

# Vistas CRUD para Piloto
class PilotoListView(ListView):
    model = Piloto
    template_name = 'transporte/piloto_list.html'
    context_object_name = 'pilotos'

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')

        if search_query:
            queryset = queryset.filter(
                Q(nombre__icontains=search_query) |
                Q(rut__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        return context

class PilotoCreateView(CreateView):
    model = Piloto
    fields = '__all__'
    template_name = 'transporte/piloto_form.html'
    success_url = reverse_lazy('piloto_list')

class PilotoUpdateView(UpdateView):
    model = Piloto
    fields = '__all__'
    template_name = 'transporte/piloto_form.html'
    success_url = reverse_lazy('piloto_list')

class PilotoDeleteView(DeleteView):
    model = Piloto
    template_name = 'transporte/piloto_confirm_delete.html'
    success_url = reverse_lazy('piloto_list')

# Vistas CRUD para Despacho
class DespachoListView(ListView):
    model = Despacho
    template_name = 'transporte/despacho_list.html'
    context_object_name = 'despachos'
    # Optimización para cargar datos relacionados en una sola consulta
    queryset = Despacho.objects.select_related('ruta', 'vehiculo', 'aeronave', 'conductor', 'piloto').order_by('-fecha_despacho')

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        estado_filter = self.request.GET.get('estado')

        if search_query:
            queryset = queryset.filter(
                Q(ruta__origen__icontains=search_query) |
                Q(ruta__destino__icontains=search_query) |
                Q(vehiculo__patente__icontains=search_query) |
                Q(aeronave__matricula__icontains=search_query) |
                Q(conductor__nombre__icontains=search_query) |
                Q(piloto__nombre__icontains=search_query)
            )
        
        if estado_filter:
            queryset = queryset.filter(estado=estado_filter)
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        context['estado_filter'] = self.request.GET.get('estado', '')
        context['estado_choices'] = Despacho.ESTADO_CHOICES
        return context

class DespachoCreateView(CreateView):
    model = Despacho
    fields = '__all__'
    template_name = 'transporte/despacho_form.html'
    success_url = reverse_lazy('despacho_list')

class DespachoUpdateView(UpdateView):
    model = Despacho
    fields = '__all__'
    template_name = 'transporte/despacho_form.html'
    success_url = reverse_lazy('despacho_list')

class DespachoDeleteView(DeleteView):
    model = Despacho
    template_name = 'transporte/despacho_confirm_delete.html'
    success_url = reverse_lazy('despacho_list')


# --- Vistas de la API (DRF) ---

class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer
    permission_classes = [permissions.IsAuthenticated]

class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    permission_classes = [permissions.IsAuthenticated]

class AeronaveViewSet(viewsets.ModelViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    permission_classes = [permissions.IsAuthenticated]

class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    permission_classes = [permissions.IsAuthenticated] # Protegido como pide la evaluación

class PilotoViewSet(viewsets.ModelViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    permission_classes = [permissions.IsAuthenticated] # Protegido como pide la evaluación

class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.all().order_by('-fecha_despacho')
    serializer_class = DespachoSerializer
    permission_classes = [permissions.IsAuthenticated] # Protegido como pide la evaluación
