from django.core.exceptions import ValidationError
from django.db import models
import os
import magic
import zipfile
import io


# Create your models here.
def validar_archivo_libro(archivo):
    extensiones_permitidas = ['.pdf', '.epub']
    extension = os.path.splitext(archivo.name)[1].lower()

    if extension not in extensiones_permitidas:
        raise ValidationError('Solo se permiten archivos PDF y EPUB')

    tamanio_maximo = 20 * 1024 * 1024

    if archivo.size > tamanio_maximo:
        raise ValidationError('El archivo no puede superar los 20 MB')

    contenido = archivo.read(2048)
    archivo.seek(0)

    if extension == '.pdf':
        tipo_archivo = magic.from_buffer(contenido, mime=True)

        if tipo_archivo != 'application/pdf':
            raise ValidationError('El contenido del archivo no corresponde a un PDF')
    elif extension == '.epub':
        try:
            archivo.seek(0)

            with zipfile.ZipFile(archivo) as epub:
                if 'mimetype' not in epub.namelist():
                    raise ValidationError('El archivo EPUB no contiene el archivo mimetype')

                tipo_epub = epub.read('mimetype').decode('utf-8')

                if tipo_epub != 'application/epub+zip':
                    raise ValidationError('El contenido del archivo no corresponde a un EPUB')

        except zipfile.BadZipFile:
            raise ValidationError('El archivo EPUB no es un archivo ZIP valido')

        finally:
            archivo.seek(0)

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'

    def __str__(self):
        return f"{self.nombre} {self.apellido}".strip()


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    isbn = models.CharField(max_length=20, unique=True, null=True, blank=True)
    codigo_interno = models.CharField(max_length=30, unique=True, null=True, blank=True)
    titulo = models.CharField(max_length=250)
    autores = models.ManyToManyField(Autor, related_name='libros')
    categorias = models.ManyToManyField(Categoria, related_name='libros', blank=True)
    archivo = models.FileField(upload_to='libros/', validators=[validar_archivo_libro])
    formato = models.CharField(max_length=10)
    portada = models.ImageField(upload_to='portadas/', blank=True, null=True)
    anio_publicacion = models.PositiveIntegerField(null=True, blank=True)
    descripcion = models.TextField(blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Libro'
        verbose_name_plural = 'Libros'

    def clean(self): 
        super().clean()
        if not self.isbn and not self.codigo_interno:
         raise ValidationError('El libro debe tener un ISBN o un código interno')

    
    def __str__(self):
        return self.titulo
