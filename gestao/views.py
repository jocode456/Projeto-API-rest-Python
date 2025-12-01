from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Projeto, Tarefa
from .serializers import ProjetoSerializer, TarefaSerializer

class ProjetoViewSet(viewsets.ModelViewSet):
    queryset = Projeto.objects.all()
    serializer_class = ProjetoSerializer

class TarefaViewSet(viewsets.ModelViewSet):
    queryset = Tarefa.objects.all()
    serializer_class = TarefaSerializer
    
    # Configuração de filtros [cite: 92]
    filter_backends = [DjangoFilterBackend] 
    # Permite filtrar tarefas pelo ID do projeto (Ex: /tarefas/?projeto=1)
    filterset_fields = ['projeto', 'status', 'prioridade']