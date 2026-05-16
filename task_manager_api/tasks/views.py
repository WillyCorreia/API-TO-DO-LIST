# tasks/views.py
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
from .models import Task, Category
from .serializers import TaskSerializer, CategorySerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class TaskViewSet(viewsets.ModelViewSet): # [cite: 301]
    queryset = Task.objects.all().order_by('-created_at') # [cite: 304]
    serializer_class = TaskSerializer

    # Action original da aula [cite: 305-310]
    @action(detail=True, methods=['post'])
    def concluir(self, request, pk=None):
        task = self.get_object()
        task.is_done = True
        task.save()
        return Response({'status': 'tarefa concluída', 'id': task.id})

    # Desafio 02: Endpoint de tarefas atrasadas 
    @action(detail=False, methods=['get'])
    def atrasadas(self, request):
        # Data de 7 dias atrás usando timezone.now() [cite: 548]
        limite = timezone.now() - timedelta(days=7)
        
        # Filtra is_done=False e created_at menor que o limite (mais de 7 dias atrás) [cite: 548]
        tarefas = Task.objects.filter(is_done=False, created_at__lt=limite)
        
        serializer = self.get_serializer(tarefas, many=True)
        return Response(serializer.data)