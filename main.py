"""Script de demonstração dos padrões Simple Factory e Factory Method.

Executa exemplos de:
- Sistema de Pagamento (Factory Method)
- Sistema de Notificação (Simple Factory)
"""

from __future__ import annotations

from src.pagamento.factories import FactoryPagamentoOnline, FactoryPagamentoOffline
from src.pagamento.cliente import processar_pagamento

from src.notificacao.cliente import enviar_notificacao


def demo_pagamentos() -> None:
    print("\n=== Pagamentos (Factory Method) ===")

    factory_online = FactoryPagamentoOnline()
    factory_offline = FactoryPagamentoOffline()

    processar_pagamento(factory_online, metodo="cartao", valor=199.90, numero_cartao="4111-1111-1111-1111", titular="Lucas")
    processar_pagamento(factory_online, metodo="pix", valor=59.50, chave_pix="lucas.indigo@bandconquista.com.br")
    processar_pagamento(factory_offline, metodo="boleto", valor=349.00, codigo_barras="23793381286000000001999000012345678901234567")


def demo_notificacoes() -> None:
    print("\n=== Notificações (Simple Factory) ===")

    enviar_notificacao(destino="lucas.indigo@bandconquista.com.br", mensagem="Seu pedido foi confirmado.", canal="email")
    enviar_notificacao(destino="+55 11 99999-0000", mensagem="Código de verificação: 123456", urgente=True)
    enviar_notificacao(destino="+55 21 98888-7777", mensagem="Promoção imperdível!", canal="whatsapp")


if __name__ == "__main__":
    demo_pagamentos()
    demo_notificacoes()

