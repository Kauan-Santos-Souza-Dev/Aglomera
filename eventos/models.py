from django.db import models

class Evento(models.Model):
    nome = models.CharField(max_length=100)