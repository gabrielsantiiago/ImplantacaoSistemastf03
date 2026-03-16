# TF03 - Sistema de Blog Multi-Container

## Aluno

- **Nome:** Gabriel Santiago de Andrade
- **RA:** 6324647
- **Curso:** Análise e Desenvolvimento de Sistemas

## Arquitetura

- **Nginx Proxy:** Load balancer e proxy reverso
- **Frontend:** Interface web (HTML/CSS/JS)
- **Backend:** API REST (Python Flask)
- **Database:** MySQL com persistência

## Estrutura do Projeto

```
TF03/
├── docker-compose.yml
├── nginx/
│   └── nginx.conf
├── frontend/
│   ├── Dockerfile
│   ├── index.html
│   ├── post.html
│   ├── novo-post.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
├── backend/
│   ├── Dockerfile
│   ├── app.py
│   ├── requirements.txt
│   └── models/
│       └── post.py
├── database/
│   └── init.sql
└── docs/
    ├── api.md
    └── architecture.md
```

## Como Executar

1. Clone o repositório
2. Execute: `docker-compose up -d`
3. Acesse: http://localhost

## Comandos Úteis

```bash
# Iniciar todos os serviços
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar serviços
docker-compose down

# Parar e remover volumes
docker-compose down -v
```

## Endpoints da API

- `GET /health` - Health check
- `GET /api/posts` - Listar todos os posts
- `GET /api/posts/:id` - Obter post específico
- `POST /api/posts` - Criar novo post
- `PUT /api/posts/:id` - Atualizar post
- `DELETE /api/posts/:id` - Deletar post

## Tecnologias

- Docker & Docker Compose
- Nginx (Proxy Reverso)
- Python Flask (Backend)
- MySQL 8.0 (Database)
- HTML/CSS/JavaScript (Frontend)
