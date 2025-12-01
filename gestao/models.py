from django.db import models

class Projeto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return self.nome 

class Tarefa(models.Model):
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE) 
    titulo = models.CharField(max_length=100)
    status = models.CharField(max_length=50) 
    prioridade = models.CharField(max_length=50) 
    data_limite = models.DateField()

    def __str__(self):
        return self.titulo