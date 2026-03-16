# API Documentation

## Base URL
```
http://localhost/api
```

## Endpoints

### Health Check
```
GET /health
```
Verifica o status da API.

**Response:**
```json
{
  "status": "healthy"
}
```

---

### Listar Todos os Posts
```
GET /api/posts
```
Retorna todos os posts ordenados por data de criação (mais recentes primeiro).

**Response:**
```json
[
  {
    "id": 1,
    "title": "Título do Post",
    "content": "Conteúdo do post...",
    "author": "Nome do Autor",
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00"
  }
]
```

---

### Obter Post Específico
```
GET /api/posts/:id
```
Retorna um post específico pelo ID.

**Parameters:**
- `id` (path parameter) - ID do post

**Response:**
```json
{
  "id": 1,
  "title": "Título do Post",
  "content": "Conteúdo do post...",
  "author": "Nome do Autor",
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

**Error Response (404):**
```json
{
  "error": "Post not found"
}
```

---

### Criar Novo Post
```
POST /api/posts
```
Cria um novo post.

**Request Body:**
```json
{
  "title": "Título do Post",
  "content": "Conteúdo do post...",
  "author": "Nome do Autor"
}
```

**Response (201):**
```json
{
  "id": 5,
  "message": "Post created successfully"
}
```

**Error Response (400):**
```json
{
  "error": "Missing required fields"
}
```

---

### Atualizar Post
```
PUT /api/posts/:id
```
Atualiza um post existente.

**Parameters:**
- `id` (path parameter) - ID do post

**Request Body:**
```json
{
  "title": "Título Atualizado",
  "content": "Conteúdo atualizado...",
  "author": "Nome do Autor"
}
```

**Response:**
```json
{
  "message": "Post updated successfully"
}
```

**Error Response (404):**
```json
{
  "error": "Post not found"
}
```

---

### Deletar Post
```
DELETE /api/posts/:id
```
Deleta um post existente.

**Parameters:**
- `id` (path parameter) - ID do post

**Response:**
```json
{
  "message": "Post deleted successfully"
}
```

**Error Response (404):**
```json
{
  "error": "Post not found"
}
```

---

## Error Handling

Todos os endpoints podem retornar erro 500 em caso de falha no servidor:

```json
{
  "error": "Mensagem de erro detalhada"
}
```

## CORS

A API possui CORS habilitado para permitir requisições do frontend.
