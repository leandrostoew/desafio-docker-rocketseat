# Desafio Docker - Multi-container Application

## Sobre o projeto

Este projeto implementa uma aplicação multi-container usando Docker Compose, com os seguintes serviços:

- **App**: Aplicação Flask em Python
- **Nginx**: Proxy reverso
- **PostgreSQL**: Banco de dados
- **Redis**: Cache

## Estrutura do projeto

```
├── app/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── nginx/
│   └── nginx.conf
├── docker-compose.yml
└── README.md
```

## Como executar

1. **Crie o arquivo `.env`** com as seguintes variáveis:

```env
# Application
APP_PORT=8080
APP_ENV=production

# Database
POSTGRES_DB=myapp
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres123
DATABASE_URL=postgresql://postgres:postgres123@db:5432/myapp

# Redis
REDIS_HOST=redis
REDIS_PORT=6379

# Public access
PUBLIC_HTTP_PORT=8080
```

2. **Execute o projeto:**

```bash
docker-compose up -d
```

3. **Acesse a aplicação:**

- http://localhost:8080 - Página principal
- http://localhost:8080/health - Health check
- http://localhost:8080/cache - Teste do Redis
- http://localhost:8080/db - Teste do PostgreSQL

## Características implementadas

### ✅ Multi-container
- 4 serviços independentes
- Comunicação entre containers

### ✅ Redes
- Rede `front`: Nginx ↔ App
- Rede `back`: App ↔ Database ↔ Redis
- Isolamento de segurança

### ✅ Volumes
- Volume persistente para PostgreSQL (`pgdata`)

### ✅ Variáveis de ambiente
- Configuração flexível via `.env`
- Segurança com variáveis sensíveis

### ✅ Healthchecks
- PostgreSQL, Nginx e App
- Dependências configuradas

### ✅ Dockerfile otimizado
- Multi-stage build
- Imagem slim para produção

## Comandos úteis

```bash
# Ver logs
docker-compose logs -f

# Parar serviços
docker-compose down

# Rebuild
docker-compose up --build

# Limpar volumes
docker-compose down -v
```
