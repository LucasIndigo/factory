# Atividade – Simple Factory e Factory Method

## Objetivo
Aplicar os padrões de projeto Simple Factory e Factory Method para desacoplar a criação de objetos de sua utilização, promovendo flexibilidade e extensibilidade.

## Visão Geral
O projeto contém dois módulos independentes:
- Sistema de Pagamento usando Factory Method
- Sistema de Notificação usando Simple Factory

Cada módulo define uma hierarquia de produtos (classes que representam o que é criado) e uma fábrica responsável por decidir qual implementação concreta instanciar.

## Estrutura do Projeto
```
Factory/
├─ src/
│  ├─ pagamento/
│  │  ├─ base.py           # Produtos: Pagamento, Cartao, Boleto, Pix
│  │  ├─ factories.py      # Creators: PagamentoFactory, Online, Offline
│  │  └─ cliente.py        # Cliente que usa a fábrica
│  └─ notificacao/
│     ├─ base.py           # Produtos: Notificacao e canais
│     ├─ factory.py        # Simple Factory: NotificacaoFactory
│     └─ cliente.py        # Cliente que usa a fábrica
└─ main.py                 # Script de demonstração
```

## Padrões de Projeto

### Factory Method (Sistema de Pagamento)
- Produto abstrato: `Pagamento`
- Produtos concretos: `PagamentoCartao`, `PagamentoBoleto`, `PagamentoPix`
- Fábrica abstrata (Creator): `PagamentoFactory` com `criar_pagamento(metodo, **kwargs)`
- Fábricas concretas: `FactoryPagamentoOnline` e `FactoryPagamentoOffline`
- Cliente: `processar_pagamento(...)` usa apenas a fábrica e o contrato `Pagamento`

Decisão de criação é delegada às subclasses do Creator, mantendo o cliente desacoplado dos tipos concretos.

Arquivos relevantes:
- `src/pagamento/base.py`
- `src/pagamento/factories.py`
- `src/pagamento/cliente.py`

### Simple Factory (Sistema de Notificação)
- Produto abstrato: `Notificacao`
- Produtos concretos: `NotificacaoEmail`, `NotificacaoSMS`, `NotificacaoWhatsApp`
- Fábrica simples: `NotificacaoFactory.criar(destino, mensagem, canal=None, urgente=False)`
- Cliente: `enviar_notificacao(...)` usa a fábrica para obter a instância apropriada

A lógica de criação fica concentrada em uma única classe utilitária (não há herança de fábricas), simplificando a decisão de qual produto usar.

Arquivos relevantes:
- `src/notificacao/base.py`
- `src/notificacao/factory.py`
- `src/notificacao/cliente.py`

## Como Executar


1. Navegue até a pasta `Factory` no terminal.
2. Execute:
   ```bash
   python main.py
   ```

## Saída Esperada (exemplo)
```
=== Pagamentos (Factory Method) ===
[Cartão] Processando pagamento de R$ 199,90 para Lucas.
[PIX] Enviando R$ 59,50 para chave lucas.indigo@bandconquista.com.br.
[Boleto] Gerando boleto de R$ 349,00 - código: 23793381286000000001999000012345678901234567.

=== Notificações (Simple Factory) ===
[Email] Para: lucas.indigo@bandconquista.com.br | Mensagem: Seu pedido foi confirmado.
[SMS] Para: +55 11 99999-0000 | Mensagem: Código de verificação: 123456
[WhatsApp] Para: +55 21 98888-7777 | Mensagem: Promoção imperdível!
```

## Decisões de Design
- Pagamentos com Factory Method: permite múltiplas fábricas concretas que podem evoluir independentemente (ex.: novas políticas para meios online vs offline).
- Notificações com Simple Factory: centraliza a lógica de criação em um único ponto, útil para cenários com regras simples como urgência e preferência de canal.
- Uso de `abc.ABC` e `@abstractmethod` para reforçar contratos das hierarquias.
- Docstrings em todas as classes e funções para facilitar entendimento.

## Extensões Possíveis
- Adicionar novos meios de pagamento (ex.: `PagamentoCripto`) apenas implementando `Pagamento` e atualizando a fábrica relevante.
- Incluir novos canais de notificação (ex.: `NotificacaoPush`) e ajustar a `NotificacaoFactory`.
- Trocar a decisão de criação por configuração externa (JSON/env), mantendo clientes desacoplados.

## Licença
Uso acadêmico/educacional.
