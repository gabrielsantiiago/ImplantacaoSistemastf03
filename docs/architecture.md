# Arquitetura do Sistema

## Visão Geral

O sistema de blog é composto por 4 containers Docker orquestrados via Docker Compose:

```
┌─────────────────────────────────────────────────────────┐
│                    Cliente (Browser)                     │
└────────────────────────┬────────────────────────────────┘
                         │ HTTP :80
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   Nginx Proxy (Alpine)                   │
│                  - Load Balancer                         │
│                  - Proxy Reverso                         │
└──────────────┬──────────────────────┬───────────────────┘
               │                      │
               │ :3000                │ :5000
               ▼                      ▼
┌──────────────────────┐    ┌────────────────────────────┐
│   Frontend (Nginx)   │    │   Backend (Flask/Python)   │
│   - HTML/CSS/JS      │    │   - API REST               │
│   - Interface Web    │    │   - Lógica de Negócio      │
└──────────────────────┘    └────────────┬───────────────┘
                                         │ :3306
                                         ▼
                            ┌────────────────────────────┐
                            │    Database (MySQL 8.0)    │
                            │    - Persistência          │
                            │    - Volume Nomeado        │
                            └────────────────────────────┘
```

## Componentes

### 1. Nginx Proxy (nginx-proxy)
- **Imagem:** nginx:alpine
- **Porta:** 80 (exposta)
- **Função:** 
  - Recebe todas as requisições HTTP
  - Roteia `/` para o frontend
  - Roteia `/api/*` e `/health` para o backend
  - Load balancing (preparado para escalar)
- **Volumes:**
  - `./nginx/nginx.conf` → Configuração
  - `nginx-logs` → Logs persistentes

### 2. Frontend (frontend)
- **Build:** ./frontend/Dockerfile
- **Base:** nginx:alpine
- **Porta:** 3000 (interna)
- **Função:**
  - Servir arquivos estáticos (HTML/CSS/JS)
  - Interface do usuário
  - Consumir API do backend
- **Páginas:**
  - `index.html` - Lista de posts
  - `post.html` - Visualização de post
  - `novo-post.html` - Formulário de criação

### 3. Backend (backend)
- **Build:** ./backend/Dockerfile
- **Base:** python:3.11-slim
- **Porta:** 5000 (interna)
- **Função:**
  - API REST completa
  - Validação de dados
  - Comunicação com banco de dados
- **Dependências:**
  - Flask 3.0.0
  - Flask-CORS 4.0.0
  - mysql-connector-python 8.2.0
- **Variáveis de Ambiente:**
  - `DB_HOST=database`
  - `DB_USER=bloguser`
  - `DB_PASSWORD=blogpass`
  - `DB_NAME=blogdb`

### 4. Database (database)
- **Imagem:** mysql:8.0
- **Porta:** 3306 (interna)
- **Função:**
  - Armazenamento persistente
  - Gerenciamento de dados
- **Volumes:**
  - `blog-data` → Dados do MySQL
  - `./database/init.sql` → Script de inicialização
- **Credenciais:**
  - Root: rootpass
  - User: bloguser
  - Password: blogpass
  - Database: blogdb

## Rede

### blog-network (Bridge)
- Rede isolada para comunicação inter-container
- Permite resolução de nomes por hostname
- Containers se comunicam usando nomes de serviço

## Volumes

### blog-data
- **Tipo:** Named volume
- **Função:** Persistir dados do MySQL
- **Localização:** Gerenciado pelo Docker

### nginx-logs
- **Tipo:** Named volume
- **Função:** Armazenar logs do Nginx
- **Localização:** Gerenciado pelo Docker

## Fluxo de Dados

### Listar Posts
1. Browser → `GET http://localhost/`
2. Nginx Proxy → Frontend (porta 3000)
3. Frontend carrega → JavaScript faz `GET /api/posts`
4. Nginx Proxy → Backend (porta 5000)
5. Backend → MySQL (porta 3306)
6. MySQL retorna dados → Backend
7. Backend retorna JSON → Frontend
8. Frontend renderiza posts

### Criar Post
1. Browser → Formulário em `/novo-post.html`
2. JavaScript → `POST /api/posts` com dados
3. Nginx Proxy → Backend
4. Backend valida dados → MySQL INSERT
5. MySQL confirma → Backend
6. Backend retorna ID → Frontend
7. Frontend redireciona para post criado

## Dependências

```yaml
nginx-proxy:
  depends_on: [frontend, backend]

frontend:
  depends_on: [backend]

backend:
  depends_on:
    database:
      condition: service_healthy
```

## Health Checks

### Frontend
- Comando: `wget --quiet --tries=1 --spider http://localhost:3000`
- Intervalo: 30s
- Timeout: 10s
- Retries: 3

### Backend
- Comando: `curl -f http://localhost:5000/health`
- Intervalo: 30s
- Timeout: 10s
- Retries: 3

### Database
- Comando: `mysqladmin ping -h localhost`
- Intervalo: 10s
- Timeout: 5s
- Retries: 5

## Restart Policy

Todos os containers: `unless-stopped`
- Reiniciam automaticamente em caso de falha
- Não reiniciam se parados manualmente

## Escalabilidade

A arquitetura permite:
- Escalar frontend horizontalmente (múltiplas instâncias)
- Escalar backend horizontalmente (múltiplas instâncias)
- Nginx faz load balancing automaticamente
- Database pode ser migrado para cluster MySQL

## Segurança

- Portas internas não expostas ao host
- Comunicação via rede isolada
- Credenciais via variáveis de ambiente
- Volumes com permissões adequadas
- Nginx como único ponto de entrada
