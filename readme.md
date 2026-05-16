# Task Manager API

Uma API RESTful completa para gerenciamento de tarefas, desenvolvida com Python e Django REST Framework.

# Como Rodar o Projeto

1. Clone o repositório e acesse a pasta.
2. Crie e ative um ambiente virtual:
   `python -m venv venv`
   `venv\Scripts\activate` (ou `source venv/bin/activate` no Linux)
3. Instale as dependências:
   `pip install -r requirements.txt` *(ou instale `django` e `djangorestframework`)*
4. Aplique as migrações do banco de dados:
   `python manage.py migrate`
5. Inicie o servidor local:
   `python manage.py runserver`

# Endpoints Disponíveis

A API roda baseada em `/api/`. Os principais recursos são:
Quando rodar vai ter uma url, com essa url você apenas acrescenta mais esses endpoints ex.:
- `http://127.0.0.1:8000/api/tasks/`

Para acessar essas rotas é preciso que a api esteja rodando sem erros!

- `GET /api/tasks/` - Lista todas as tarefas.
# Em curl -
    curl --request GET \
    --url http://127.0.0.1:8000/api/tasks/

- `POST /api/tasks/` - Cria uma nova tarefa.
# Em curl - 
    curl --request POST \
    --url 'http://127.0.0.1:8000/api/tasks/?=' \
    --header 'Content-Type: application/json' \
    --data '{
    "title": {seu_titulo},
    "description": {sua_descricao},
    "priority": {HIGH/MED/LOW}},
    "is_done": {false/true},
    "category": {id_categoria}
    }'

- `GET /api/tasks/{id}/` - Busca detalhes de uma tarefa específica.
# Em curl - 
    curl --request GET \
    --url http://127.0.0.1:8000/api/tasks/{id}/

- `PUT /api/tasks/{id}/` - Atualiza a tarefa por completo.
# Em curl - 
    curl --request PUT \
    --url http://127.0.0.1:8000/api/tasks/{id}/ \
    --header 'Content-Type: application/json' \
    --data '{
    "title": {seu_titulo},
    "description": {sua_descricao},
    "priority": {HIGH/MED/LOW}},
    "is_done": {false/true},
    "category": {id_categoria}
    }'

- `PATCH /api/tasks/{id}/` - Atualiza apenas alguns campos.
# Em curl - 
    curl --request PATCH \
    --url http://127.0.0.1:8000/api/tasks/{id}/ \
    --header 'Content-Type: application/json' \
    --data '{
        "is_done": {false/true},
        "description": {sua_descricao}
    }' 

- `DELETE /api/tasks/{id}/` - Remove a tarefa.
# Em curl - 
    curl --request DELETE \
    --url http://127.0.0.1:8000/api/tasks/{id}/

- `POST /api/tasks/{id}/concluir/` - Marca uma tarefa como concluída.
# Em curl - 
    curl --request POST \
    --url http://127.0.0.1:8000/api/tasks/{id}/concluir/

- `GET /api/tasks/atrasadas/` - Retorna tarefas não concluídas criadas há mais de 7 dias.
# Em curl - 
    curl --request GET \
  --url http://127.0.0.1:8000/api/tasks/atrasadas/

- `POST /api/categories/` - Cria uma categoria
# Em curl - 
    curl --request POST \
    --url http://127.0.0.1:8000/api/categories/ \
    --header 'Content-Type: application/json' \
    --data '{
    "name": "Estudos"
    }'

*(A API também possui rotas similares em `/api/categories/` para criar/mostrar/atualizar/deletar categorias).*

## 💡 Exemplo de Payload JSON (POST /api/tasks/)

```json
{
  "title": "Estudar Para Wendell",
  "description": "Ver o google classroom",
  "priority": "HIGH",
  "is_done": false,
  "category": 1
}