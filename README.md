# Exercício 4.2 — MCP server local que consome a API (4.1)

**Aluno:** Leonardo Resende Carvalho
**Disciplina:** IDP-TD 2026

## O que este projeto faz

MCP server local que expõe tools para criar e listar tarefas chamando a API REST do Exercício 4.1 (`http://localhost:8000`).

## Como rodar

Suba a API do 4.1 em `http://localhost:8000` e execute `python cliente_teste.py`.

## Reflexão — o que o MCP abstraiu

O MCP tornou irrelevante para quem chama a tool conhecer a URL base, os métodos e rotas HTTP, o formato JSON da requisição e o transporte de rede da API REST.
