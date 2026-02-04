from django.db import models

class PeliculaFavorita(models.Model):
    tmdb_id = models.IntegerField(unique=True) # ID original de la película
    titulo = models.CharField(max_length=200)
    poster_url = models.URLField()
    resena = models.TextField()
    calificacion = models.IntegerField() # Del 1 al 10

    def __str__(self):
        return self.titulo