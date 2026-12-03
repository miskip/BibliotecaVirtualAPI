from rest_framework import serializers
from .models import Autor, Categoria, Libro



class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = '__all__'

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'

class LibroSerializer(serializers.ModelSerializer):
    autores = AutorSerializer(many=True, read_only=True)
    categorias = CategoriaSerializer(many=True, read_only=True)

    autores_ids = serializers.PrimaryKeyRelatedField( queryset=Autor.objects.all(), many=True, write_only=True, source='autores')
    categorias_ids = serializers.PrimaryKeyRelatedField(queryset=Categoria.objects.all(), many=True, write_only=True, 
                                                        source='categorias', required=False)

    def validate(self, data):
        isbn = data.get('isbn', getattr(self.instance, 'isbn', None))
        codigo_interno = data.get( 'codigo_interno',
            getattr(self.instance, 'codigo_interno', None) )

        if not isbn and not codigo_interno:
            raise serializers.ValidationError( 'El libro debe tener un ISBN o un código interno')

        return data

    class Meta:
        model = Libro
        fields = '__all__'

