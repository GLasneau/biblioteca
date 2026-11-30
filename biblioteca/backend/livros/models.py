from django.db import models


class Livro(models.Model):
    GENERO_CHOICES = [
        ('FICCAO', 'Ficção'),
        ('TECNICO', 'Técnico'),
        ('DIDATICO', 'Didático'),
    ]

    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=10, choices=GENERO_CHOICES)
    ano_publicacao = models.IntegerField()

    def __str__(self):
        return f"{self.titulo} ({self.autor})"
