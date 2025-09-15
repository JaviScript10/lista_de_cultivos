from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django import forms
from .models import Cultivo

class CultivoListView(ListView):
    model = Cultivo
    template_name = "huerto/cultivo_lista.html"
    context_object_name = "cultivos"

class CultivoCreateView(CreateView):
    model = Cultivo
    fields = ["nombre", "fecha_siembra", "estado", "sector"]
    template_name = "huerto/cultivo_form.html"
    success_url = reverse_lazy("cultivos:lista")
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Agregar clases de Bootstrap a los campos
        form.fields['nombre'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Ej: Tomate Cherry'})
        form.fields['fecha_siembra'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        form.fields['estado'].widget.attrs.update({'class': 'form-select'})
        form.fields['sector'].widget.attrs.update({'class': 'form-select'})
        return form
    
    def post(self, request, *args, **kwargs):
        print("=== DATOS RECIBIDOS ===")
        print("POST data:", request.POST)
        return super().post(request, *args, **kwargs)
    
    def form_valid(self, form):
        print("=== FORMULARIO VÁLIDO ===")
        print("Datos:", form.cleaned_data)
        resultado = super().form_valid(form)
        print("Cultivo guardado:", self.object)
        return resultado
    
    def form_invalid(self, form):
        print("=== FORMULARIO INVÁLIDO ===")
        print("Errores:", form.errors)
        return super().form_invalid(form)

class CultivoUpdateView(UpdateView):
    model = Cultivo
    fields = ["nombre", "fecha_siembra", "estado", "sector"]
    template_name = "huerto/cultivo_form.html"
    success_url = reverse_lazy("cultivos:lista")
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Agregar clases de Bootstrap a los campos
        form.fields['nombre'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Ej: Tomate Cherry'})
        form.fields['fecha_siembra'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        form.fields['estado'].widget.attrs.update({'class': 'form-select'})
        form.fields['sector'].widget.attrs.update({'class': 'form-select'})
        return form

class CultivoDeleteView(DeleteView):
    model = Cultivo
    template_name = "huerto/cultivo_confirmar_eliminar.html"
    success_url = reverse_lazy("cultivos:lista")