from rest_framework import viewsets
from .models import PeliculaFavorita
from .serializers import PeliculaSerializer

class PeliculaViewSet(viewsets.ModelViewSet):
    queryset = PeliculaFavorita.objects.all()
    serializer_class = PeliculaSerializer