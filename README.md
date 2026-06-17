# Desafio Supabase + Z-API

## Objetivo

Desenvolver uma aplicação em Python capaz de buscar contatos cadastrados no Supabase e enviar mensagens personalizadas via WhatsApp utilizando a Z-API.

A mensagem enviada é:

Olá, <nome_contato> tudo bem com você?

## Tecnologias Utilizadas

* Python
* Supabase
* Z-API
* Requests
* Python Dotenv

## Estrutura da Tabela

Tabela: `Contatos`

Campos:

* `id`
* `nome`
* `telefone`

## Variáveis de Ambiente

Criar um arquivo `.env` na raiz do projeto:

```env
SUPABASE_URL=
SUPABASE_KEY=

ZAPI_INSTANCE_ID=
ZAPI_TOKEN=
```

## Instalação

Criar ambiente virtual:

```bash
python -m venv venv
```

Ativar ambiente virtual:

```bash
venv\Scripts\activate
```

Instalar dependências:

```bash
pip install -r requirements.txt
```

## Execução

```bash
python main.py
```

## Funcionamento

1. Busca até 3 contatos cadastrados no Supabase.
2. Personaliza a mensagem utilizando o nome do contato.
3. Envia a mensagem via WhatsApp utilizando a Z-API.

Exemplo de mensagem:

```text
Olá, Artur tudo bem com você?
```
