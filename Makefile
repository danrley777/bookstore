COMPOSE := docker compose
WEB_SERVICE := web
RUN_WEB := $(COMPOSE) run --rm $(WEB_SERVICE)
EXEC_WEB := $(COMPOSE) exec $(WEB_SERVICE)

.DEFAULT_GOAL := help

.PHONY: help build up down restart ps logs test check makemigrations migrate shell superuser install update

help: ## Exibe os comandos disponíveis
	@echo "Uso: make <alvo>"
	@echo ""
	@echo "  build            Constrói a imagem Docker"
	@echo "  up               Constrói e inicia os serviços"
	@echo "  down             Encerra os serviços"
	@echo "  restart          Reinicia o serviço web"
	@echo "  ps               Exibe o estado dos serviços"
	@echo "  logs             Acompanha os logs do Django"
	@echo "  test             Executa os testes"
	@echo "  check            Executa as verificações do Django"
	@echo "  makemigrations   Cria novas migrações"
	@echo "  migrate          Aplica as migrações"
	@echo "  shell            Abre o shell do Django"
	@echo "  superuser        Cria um superusuário"
	@echo "  install          Instala dependências com Poetry"
	@echo "  update           Atualiza dependências com Poetry"

build: ## Constrói a imagem Docker
	$(COMPOSE) build

up: ## Constrói e inicia os serviços
	$(COMPOSE) up --build --detach

down: ## Encerra os serviços
	$(COMPOSE) down

restart: ## Reinicia o serviço web
	$(COMPOSE) restart $(WEB_SERVICE)

ps: ## Exibe o estado dos serviços
	$(COMPOSE) ps

logs: ## Acompanha os logs do Django
	$(COMPOSE) logs --follow $(WEB_SERVICE)

test: ## Executa os testes em um container temporário
	$(RUN_WEB) pytest -q

check: ## Executa as verificações do Django
	$(RUN_WEB) python manage.py check

makemigrations: ## Cria novas migrações
	$(EXEC_WEB) python manage.py makemigrations

migrate: ## Aplica as migrações
	$(EXEC_WEB) python manage.py migrate --noinput

shell: ## Abre o shell do Django
	$(EXEC_WEB) python manage.py shell

superuser: ## Cria um superusuário
	$(EXEC_WEB) python manage.py createsuperuser

install: ## Instala dependências locais com Poetry
	poetry install

update: ## Atualiza dependências e o arquivo de lock
	poetry update
