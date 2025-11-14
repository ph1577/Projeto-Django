from django.db import models
from django.contrib.auth.models import User

class Receita(models.Model):
    titulo = models.CharField(max_length=100)
    ingredientes = models.TextField()
    modo_preparo = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    imagem = models.ImageField(upload_to='imagens/', blank=True, null=True)

    def __str__(self):
        return self.titulo
