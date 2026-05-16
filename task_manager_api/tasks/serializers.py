# tasks/serializers.py
from rest_framework import serializers
from .models import Task, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class TaskSerializer(serializers.ModelSerializer): # [cite: 239]
    # Desafio 01: Mostrar o nome da categoria 
    category_name = serializers.ReadOnlyField(source='category.name')

    class Meta:
        model = Task # [cite: 241]
        fields = [
            'id', 'title', 'description', 'priority', 
            'is_done', 'category', 'category_name', 
            'created_at', 'updated_at'
        ] # [cite: 246-253]
        read_only_fields = ['id', 'created_at', 'updated_at'] # [cite: 254-257]

    # Desafio 03: Validação de prioridade [cite: 536, 550-553]
    def validate(self, data):
        priority = data.get('priority')
        is_done = data.get('is_done', False)

        # Só verifica se estamos tentando criar/atualizar para 'HIGH' e ela não está concluída
        if priority == 'HIGH' and not is_done:
            # Conta quantas tarefas 'HIGH' não concluídas já existem no banco
            high_count = Task.objects.filter(priority='HIGH', is_done=False).count()
            
            # Se for >= 3, lança um ValidationError [cite: 552, 553]
            if high_count >= 3:
                raise serializers.ValidationError({
                    "priority": "Não é possível criar a tarefa: já existem 3 tarefas com prioridade alta não concluídas."
                })
        
        return data