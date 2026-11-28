from django.db import models
from usuarios.models import Usuario, Tecnico

# Create your models here.
class Solicitacao(models.Model):
    modelo_computador = models.CharField(max_length=30)
    problema = models.CharField(max_length=100)
    descricao = models.TextField(max_length=500, null=True, blank=True)
    data = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, null=True, blank=True)
    
    def __str__(self):
        return self.modelo_computador

class Maquina(models.Model):
    modelo_computador = models.CharField(max_length=30)
    modelo_processador = models.CharField(max_length=20, null=True, blank=True)
    defeito = models.CharField(null=True, blank=True)
    data = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.modelo_computador
    
class Manutencao(models.Model):
    procedimento = models.CharField(max_length=300)
    data = models.DateTimeField()
    tecnico = models.ForeignKey(Tecnico, on_delete=models.CASCADE, null=True, blank=True)
    maquina = models.ForeignKey(Maquina, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"({self.maquina or 'Sem maquina'}) ({self.tecnico or 'Sem técnico'}) {self.data} "