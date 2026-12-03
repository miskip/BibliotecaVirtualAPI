from django.contrib import admin
from .models import Autor, Categoria, Libro


# Register your models here.

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido')
    search_fields = ('nombre', 'apellido')


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'isbn', 'codigo_interno', 'formato', 'fecha_registro', 'activo')
    search_fields = ('titulo', 'isbn', 'codigo_interno', 'autores__nombre', 'autores__apellido')
    list_filter = ('activo', 'formato', 'categorias')
    ordering = ('titulo',)
    filter_horizontal = ('autores', 'categorias')