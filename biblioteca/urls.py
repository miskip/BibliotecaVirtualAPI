from django.urls import path
from . import views

urlpatterns = [
    path('libros/', views.ListaLibrosView.as_view(), name='lista-libros'),
    path('libros/<int:pk>/', views.LibroRetrieveUpdateDestroyView.as_view(), name='detalle-libro'),
]