# Bookstore

API de livraria desenvolvida com Django REST Framework.

## Banco de dados Neon

No painel do Neon, abra o projeto e clique em **Connect**. Cadastre as duas
strings abaixo no arquivo `.env` local e nas variáveis de ambiente do Render:

- `DATABASE_URL`: conexão com **Connection pooling** habilitado, usada pela API.
- `DATABASE_URL_UNPOOLED`: conexão direta, com o pooling desabilitado, usada
  pelas migrações durante a inicialização.

As duas URLs devem manter os parâmetros fornecidos pelo Neon, incluindo
`sslmode=require` e `channel_binding=require`.

## Deploy no Render

O arquivo `render.yaml` configura um Web Service Docker e solicita as duas URLs
do Neon como segredos. O domínio `onrender.com`, HTTPS, arquivos estáticos,
migrações e o health check em `/health/` são configurados automaticamente.

Depois de preencher as variáveis, faça o deploy. A raiz `/` e `/health/`
retornam `{"status": "ok"}` quando a aplicação está disponível.
