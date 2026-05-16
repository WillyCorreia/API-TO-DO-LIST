# tasks/models.py
from django.db import models

# Desafio 01: Model Category [cite: 543, 544]
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('LOW', 'Baixa'),
        ('MED', 'Média'),
        ('HIGH', 'Alta'),
    ] # [cite: 157-161]
    
    title = models.CharField(max_length=120) # [cite: 162]
    description = models.TextField(blank=True) # [cite: 163]
    priority = models.CharField(max_length=4, choices=PRIORITY_CHOICES, default='MED') # [cite: 164]
    is_done = models.BooleanField(default=False) # [cite: 165]
    
    # Relação com a Categoria (Desafio 01) [cite: 544]
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')
    
    created_at = models.DateTimeField(auto_now_add=True) # [cite: 166]
    updated_at = models.DateTimeField(auto_now=True) # [cite: 167]

    def __str__(self):
        return self.title # [cite: 168, 169]