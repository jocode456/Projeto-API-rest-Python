from rest_framework import serializers
from .models import Projeto, Tarefa

class ProjetoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projeto
        fields = '__all__' # Expõe todos os campos: id, nome, descricao, data_criacao [cite: 72]

class TarefaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarefa
        fields = '__all__' # Expõe: id, titulo, status, prioridade, data_limite, projeto [cite: 78]