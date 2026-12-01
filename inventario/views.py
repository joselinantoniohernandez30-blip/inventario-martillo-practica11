from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Producto
from .forms import ProductoForm


class ProductoListView(ListView):
    model = Producto
    template_name = 'inventario/lista.html'
    context_object_name = 'productos'


class ProductoCreateView(CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'inventario/producto_formulario.html'
    success_url = reverse_lazy('lista')