# Biblioteca

API REST para controlar leitores, livros e empréstimos da biblioteca do campus.
Feita com Django, Django REST Framework, PostgreSQL e Docker.

## Aluno

- Nome completo: Gabriel Lasneau
- Matrícula: 202420591

## Links

- GitHub: https://github.com/GLasneau/biblioteca
- Docker Hub: https://hub.docker.com/r/lasneau/biblioteca-web

## Como rodar o projeto

Precisa ter o Git e o Docker Desktop instalados.

1. Clonar o repositório:

```
git clone https://github.com/GLasneau/biblioteca.git
cd biblioteca
```

2. Criar o `.env` a partir do exemplo:

```
copy .env.example .env
```

No Linux/Mac: `cp .env.example .env`

3. Subir o banco e a API com o Docker Compose:

```
docker compose up --build
```

4. Em outro terminal, criar o login do Admin:

```
docker compose exec web python manage.py createsuperuser
```

5. Testar:

- API: http://localhost:8000/api/livros/
- Admin: http://localhost:8000/admin/

6. Rodar os testes automáticos:

```
docker compose exec web python manage.py test
```

7. Quando terminar:

```
docker compose down
```

## Rotas

| Rota | Verbos |
|---|---|
| /api/livros/ | GET, POST |
| /api/livros/<id>/ | GET, PUT, PATCH, DELETE |
| /api/leitores/ | GET, POST |
| /api/leitores/<id>/ | GET, PUT, PATCH, DELETE |
| /api/emprestimos/ | GET, POST (filtro: ?status=EMPRESTADO ou ?status=DEVOLVIDO) |
| /api/emprestimos/<id>/ | GET, PUT, PATCH, DELETE |
| /api/emprestimos/ativos/ | GET |

## Imagem no Docker Hub

A imagem da API está publicada em https://hub.docker.com/r/lasneau/biblioteca-web com as tags `v1` e `latest`.

Para baixar:

```
docker pull lasneau/biblioteca-web:v1
```

A imagem contém só a API. O banco PostgreSQL sobe pelo `docker-compose.yml`, por isso o jeito recomendado de rodar o projeto é o da seção "Como rodar o projeto".

Como a imagem foi gerada e enviada:

```
docker build -t lasneau/biblioteca-web:v1 -t lasneau/biblioteca-web:latest ./backend
docker login
docker push lasneau/biblioteca-web:v1
docker push lasneau/biblioteca-web:latest
```
