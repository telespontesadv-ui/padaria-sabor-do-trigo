# Sabor do Trigo | Padaria Django

Projeto acadêmico de Marcos Vinícius Teles Pontes — Análise e Desenvolvimento de Sistemas, IESB. Docentes: Francisco e William.

Aplicação fictícia de pedidos para uma padaria, voltada à redução de filas e deslocamentos. Catálogo com pesquisa/filtro, carrinho em sessão, pedidos para retirada ou entrega, consulta por protocolo e administração de produtos e pedidos. Valores e produtos ilustrativos; sem pagamento online, cálculo de frete ou integração logística.

## Executar localmente

Pré-requisitos: Python 3.10 ou superior compatível com Django 5.2, pip e terminal. No diretório que contém manage.py:

```bash
python -m venv .venv
```

Ative o ambiente: Windows PowerShell `.\.venv\Scripts\Activate.ps1`; macOS/Linux `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py popular
python manage.py createsuperuser
python manage.py runserver
```

Acesse http://127.0.0.1:8000/ e http://127.0.0.1:8000/admin/. Crie suas próprias credenciais no comando createsuperuser. O SQLite é criado pelas migrações. popular insere seis produtos fictícios.

## Testes

```bash
python manage.py check
python manage.py test
```

Cenários incluídos: catálogo, compra e baixa de estoque, validação de endereço de entrega, limite de estoque e remoção do carrinho. A instalação do Django não foi possível no ambiente de elaboração por bloqueio de rede; os testes de integração ainda precisam ser executados localmente. As capturas do relatório acadêmico são prévias dos templates com dados de exemplo, não evidência de execução do servidor Django.

## Repositório

https://github.com/telespontesadv-ui/padaria-sabor-do-trigo

A hospedagem do código no GitHub não equivale à hospedagem de uma aplicação Django executável; GitHub Pages não executa Python no servidor. O relatório em PDF e suas imagens são entregues separadamente.

## Estrutura

- config/: configurações, rotas gerais e WSGI.
- loja/models.py: Produto, Pedido e ItemPedido.
- loja/views.py: catálogo, sessão, finalização e confirmação.
- loja/forms.py: validação dos dados do pedido.
- loja/admin.py: painel administrativo.
- loja/templates/loja/: interface HTML.
- loja/static/loja/style.css: estilos responsivos.
- loja/migrations/: migração inicial.
- loja/management/commands/popular.py: dados fictícios.
- loja/tests.py: testes automatizados.

## Cuidados

Somente demonstração acadêmica local. Para publicar a aplicação em produção, configure uma chave secreta forte via variável DJANGO_SECRET_KEY, desative DJANGO_DEBUG, restrinja DJANGO_ALLOWED_HOSTS, configure HTTPS e armazenamento seguro, e revise privacidade, autorização e concorrência do banco de dados. Não publique credenciais, dados de clientes reais ou o banco SQLite.

Referência: https://docs.djangoproject.com/en/5.2/
