
from rest_framework import generics
from .models import Libro
from .serializers import LibroSerializer
from django.db.models import Q


class ListaLibrosView(generics.ListAPIView):
    queryset = Libro.objects.filter(activo=True).order_by('titulo')
    serializer_class = LibroSerializer

    def get_queryset(self):
        queryset = Libro.objects.filter(activo=True)

        termino = self.request.query_params.get('buscar')

        if termino:
            queryset = queryset.filter(
                Q(titulo__icontains=termino) |
                Q(isbn__icontains=termino) |
                Q(codigo_interno__icontains=termino) |
                Q(autores__nombre__icontains=termino) |
                Q(autores__apellido__icontains=termino)
            ).distinct()

        return queryset.order_by('titulo')


class LibroRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Libro.objects.filter(activo=True)
    serializer_class = LibroSerializer
