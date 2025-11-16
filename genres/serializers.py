from rest_framework import serializers
from genres.models import Genre


class GenreSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Genre # Informando o modelo
        fields = '__all__' # Informando que serão todos os campos. Pode ser lista como ['name']
