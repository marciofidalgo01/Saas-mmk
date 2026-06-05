from django.db import models

# Create your models here.

class Usuarios(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=120)
    email = models.EmailField(max_length=120, unique=True)
    senha = models.CharField(max_length=128)
    idade = models.PositiveIntegerField(limit = 99)
    genero = models.CharField(max_length=30, choices=[('Masculino', 'Masculino'), ('Feminino', 'Feminino'), ('Outro', 'Outro'), ('Prefiro não dizer', 'Prefiro não dizer')])
    opcao_sexual = models.CharField(max_length=30, choices=[('Heterossexual', 'Heterossexual'), ('Homossexual', 'Homossexual'), ('Bissexual', 'Bissexual'), ('Outro', 'Outro'), ('Prefiro não dizer', 'Prefiro não dizer')])
    frequencia = models.PositiveIntegerField()
    data_criacao = models.DateTimeField(auto_now_add=True)
    localizacao = models.CharField(max_length=120)

class Cliente(models.Model):
    assinatura = models.CharField(max_length=50, default = 'gratuita')
    


