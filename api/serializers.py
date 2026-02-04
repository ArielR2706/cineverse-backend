from rest_framework import serializers
from .models import PeliculaFavorita

class PeliculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = PeliculaFavorita
        fields = '__all__'